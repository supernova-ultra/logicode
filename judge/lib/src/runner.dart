import 'dart:async';
import 'dart:collection';
import 'dart:convert';
import 'dart:io';
import 'dart:math';

import 'config.dart';
import 'lang/cpp.dart' show cppFlags;
import 'lang/languages.dart';
import 'sandbox.dart';
import 'types.dart';

/// Outcome of one test inside a harness run.
class CaseResult {
  final int index;

  /// ok | err | mle | sig | missing
  final String status;
  final int? timeUs;

  /// JSON text of the returned value (status ok) .
  final String? output;

  /// Exception text (status err), or signal number (status sig).
  final String? error;
  final String stdout;

  CaseResult(this.index, this.status, {this.timeUs, this.output, this.error, this.stdout = ''});
}

class ExecResult {
  final bool compileError;

  /// True when the compile error points at harness code — the user most likely
  /// changed the function signature.
  final bool signatureError;
  final String compileOutput;
  final List<CaseResult> cases;
  final int? memoryKb;
  final String? fatal;
  final bool timedOut;
  final bool outputLimit;
  final int exitCode;
  final String stderr;
  final Duration compileTime;
  final Duration runTime;

  ExecResult({
    this.compileError = false,
    this.signatureError = false,
    this.compileOutput = '',
    this.cases = const [],
    this.memoryKb,
    this.fatal,
    this.timedOut = false,
    this.outputLimit = false,
    this.exitCode = 0,
    this.stderr = '',
    this.compileTime = Duration.zero,
    this.runTime = Duration.zero,
  });
}

class _Semaphore {
  int _free;
  final _waiters = Queue<Completer<void>>();
  _Semaphore(this._free);

  Future<void> acquire() {
    if (_free > 0) {
      _free--;
      return Future.value();
    }
    final c = Completer<void>();
    _waiters.add(c);
    return c.future;
  }

  void release() {
    if (_waiters.isNotEmpty) {
      _waiters.removeFirst().complete();
    } else {
      _free++;
    }
  }
}

class Runner {
  final JudgeConfig cfg;
  final Sandbox sandbox;
  final _Semaphore _slots;
  final _rng = Random.secure();

  Runner(this.cfg)
      : sandbox = Sandbox(cfg),
        _slots = _Semaphore(cfg.maxParallel);

  /// Prepares caches (C++ precompiled header). Safe to call repeatedly.
  Future<void> warmUp() async {
    Directory(cfg.workRoot).createSync(recursive: true);
    final gch = File('${cfg.pchDir}/bits/stdc++.h.gch');
    if (gch.existsSync()) return;
    gch.parent.createSync(recursive: true);
    final header = await _findStdcHeader();
    if (header == null) {
      stderr.writeln('warning: bits/stdc++.h not found, C++ compiles will be slower');
      return;
    }
    final r = await Process.run(cfg.gxx, [...cppFlags, '-x', 'c++-header', header, '-o', gch.path]);
    if (r.exitCode != 0) {
      stderr.writeln('warning: could not build precompiled header: ${r.stderr}');
      if (gch.existsSync()) gch.deleteSync();
    }
  }

  Future<String?> _findStdcHeader() async {
    // Ask the preprocessor where it finds the header.
    final probe = await Process.run('/bin/sh', [
      '-c',
      'echo "#include <bits/stdc++.h>" | ${cfg.gxx} ${cppFlags.join(' ')} -x c++ -H -fsyntax-only - 2>&1 | head -1',
    ]);
    final line = (probe.stdout as String).trim();
    final m = RegExp(r'^\.\s+(\S+stdc\+\+\.h)$').firstMatch(line);
    return m?.group(1);
  }

  String _nonce() => List.generate(16, (_) => _rng.nextInt(16).toRadixString(16)).join();

  /// A random hex string for box names and output markers.
  String nonce() => _nonce();

  /// Runs [body] while holding one of the parallel execution slots.
  Future<T> withSlot<T>(Future<T> Function() body) async {
    await _slots.acquire();
    try {
      return await body();
    } finally {
      _slots.release();
    }
  }

  static String cleanCompilerOutput(String s) => _cleanCompilerOutput(s);

  /// Compiles [code] and runs it on [tests]. Each test is a list of single-line
  /// JSON strings, one per parameter.
  Future<ExecResult> execute({
    required Language lang,
    required Signature sig,
    required String code,
    required List<List<String>> tests,
    required int timeLimitMs,
    int memoryMb = 256,
  }) async {
    await _slots.acquire();
    final box = Directory('${cfg.workRoot}/${DateTime.now().microsecondsSinceEpoch}-${_nonce()}');
    try {
      box.createSync(recursive: true);
      for (final e in lang.sources(sig, code).entries) {
        File('${box.path}/${e.key}').writeAsStringSync(e.value);
      }
      final input = StringBuffer()..writeln(tests.length);
      for (final t in tests) {
        for (final line in t) {
          input.writeln(line);
        }
      }
      File('${box.path}/input.txt').writeAsStringSync(input.toString());

      // ---- compile / syntax check
      var compileTime = Duration.zero;
      final cc = lang.compileCmd(cfg);
      if (cc != null) {
        final r = await sandbox.run(
          cc,
          boxDir: box.path,
          limits: Limits(
            wall: const Duration(seconds: 30),
            addressSpace: lang.compileAddressSpace,
            maxOutput: 1024 * 1024,
          ),
        );
        compileTime = r.wall;
        if (r.exitCode != 0 || r.timedOut) {
          var out = _cleanCompilerOutput('${r.stdout}${r.stderr}');
          if (r.timedOut) out = 'Compilation timed out.\n$out';
          final sigErr = _harnessFiles.any((f) => out.contains('$f:'));
          return ExecResult(
            compileError: true,
            signatureError: sigErr,
            compileOutput: out,
            compileTime: compileTime,
          );
        }
      }

      // ---- run
      final perTest = (timeLimitMs * lang.timeFactor).round();
      final wallMs = min(
        lang.startupMs + 500 + tests.length * (perTest + 100),
        lang.startupMs + 25000,
      );
      final nonce = _nonce();
      final r = await sandbox.run(
        lang.runCmd(cfg, memoryMb: memoryMb),
        boxDir: box.path,
        limits: Limits(
          wall: Duration(milliseconds: wallMs),
          addressSpace: lang.addressSpaceLimit(memoryMb),
          stack: lang.stackBytes,
        ),
        env: {'LC_NONCE': nonce},
      );

      final perCaseOut = _splitStdout(r.stdout, nonce);
      final resultFile = File('${box.path}/result.txt');
      final resultText = resultFile.existsSync() ? resultFile.readAsStringSync() : '';
      final cases = <int, CaseResult>{};
      int? mem;
      String? fatal;
      for (final line in const LineSplitter().convert(resultText)) {
        if (line.startsWith('fatal ')) {
          fatal = _decodeStr(line.substring(6));
          continue;
        }
        if (line.startsWith('mem ')) {
          mem = int.tryParse(line.substring(4).trim());
          continue;
        }
        final m = RegExp(r'^(\d+) (ok|err|mle|sig) (\d+) ?(.*)$').firstMatch(line);
        if (m == null) continue;
        final i = int.parse(m.group(1)!);
        final st = m.group(2)!;
        final us = int.parse(m.group(3)!);
        final rest = m.group(4)!;
        cases[i] = CaseResult(
          i,
          st,
          timeUs: us,
          output: st == 'ok' ? rest : null,
          error: st == 'err' ? _decodeStr(rest) : (st == 'sig' ? rest : null),
          stdout: perCaseOut[i] ?? '',
        );
      }
      final list = <CaseResult>[];
      for (var i = 0; i < tests.length; i++) {
        final c = cases[i];
        if (c != null) {
          list.add(c);
        } else {
          list.add(CaseResult(i, 'missing', stdout: perCaseOut[i] ?? ''));
          break; // later tests never started
        }
      }
      return ExecResult(
        cases: list,
        memoryKb: (mem != null && mem > 0) ? mem : null,
        fatal: fatal,
        timedOut: r.timedOut,
        outputLimit: r.outputLimitExceeded,
        exitCode: r.exitCode,
        stderr: _truncate(r.stderr, 16 * 1024),
        compileTime: compileTime,
        runTime: r.wall,
      );
    } finally {
      _slots.release();
      try {
        box.deleteSync(recursive: true);
      } catch (_) {}
    }
  }

  static const _harnessFiles = ['Main.java', 'J.java', 'Nodes.java', 'Main.kt', 'J.kt', 'Nodes.kt', 'harness.cpp'];

  static String _cleanCompilerOutput(String s) {
    var out = s.replaceAll('/box/', '');
    // The C++ preamble (ListNode/TreeNode and the runtime) lives in main.cpp.
    out = out.replaceAll(RegExp(r'^In file included from .*\n', multiLine: true), '');
    return _truncate(out.trim(), 32 * 1024);
  }

  static String _truncate(String s, int max) => s.length <= max ? s : '${s.substring(0, max)}\n…';

  static String _decodeStr(String s) {
    try {
      final v = jsonDecode(s);
      return v is String ? v : s;
    } catch (_) {
      return s;
    }
  }

  static Map<int, String> _splitStdout(String out, String nonce) {
    final re = RegExp('\\n@@$nonce B (\\d+)\\n');
    final res = <int, String>{};
    final matches = re.allMatches(out).toList();
    for (var k = 0; k < matches.length; k++) {
      final m = matches[k];
      final end = k + 1 < matches.length ? matches[k + 1].start : out.length;
      res[int.parse(m.group(1)!)] = _truncate(out.substring(m.end, end), 16 * 1024);
    }
    return res;
  }
}
