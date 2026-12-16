import 'dart:io';

import 'config.dart';
import 'lang/cpp.dart' show cppFlags;
import 'runner.dart';
import 'sandbox.dart';

/// A whole program (with its own `main`) that reads stdin and writes stdout.
/// Used by the language courses, where learners write complete programs.
class ProgramLang {
  final String id;
  final String file;
  final List<String>? Function(JudgeConfig cfg) compile;
  final List<String> Function(JudgeConfig cfg, int memoryMb) run;
  final int startupMs;
  final double timeFactor;
  final int? Function(int memoryMb) addressSpace;
  final int? compileAddressSpace;

  const ProgramLang({
    required this.id,
    required this.file,
    required this.compile,
    required this.run,
    required this.startupMs,
    required this.timeFactor,
    required this.addressSpace,
    this.compileAddressSpace,
  });

  static List<String> _jvm(JudgeConfig cfg, int mb, String cp, String main) => [
        cfg.java,
        '-Xmx${mb}m',
        '-Xms32m',
        '-XX:+UseSerialGC',
        '-XX:ActiveProcessorCount=1',
        '-XX:TieredStopAtLevel=1',
        '-XX:-UsePerfData',
        '-Xshare:auto',
        '-cp',
        cp,
        main,
      ];

  static final all = <ProgramLang>[
    ProgramLang(
      id: 'kotlin',
      file: 'Main.kt',
      compile: (cfg) => [
        cfg.kotlinc,
        '-Djava.home=${cfg.javaHome}',
        '-Dkotlin.home=${cfg.kotlinHome}',
        '-nowarn',
        '-jvm-target',
        '21',
        '-d',
        'out',
        'Main.kt',
      ],
      run: (cfg, mb) => _jvm(cfg, mb, 'out:${cfg.kotlinStdlib}', 'MainKt'),
      startupMs: 800,
      timeFactor: 2,
      addressSpace: (_) => null,
    ),
    ProgramLang(
      id: 'java',
      file: 'Main.java',
      compile: (cfg) => [cfg.javac, '-J-Xmx512m', '-J-XX:+UseSerialGC', '-J-XX:TieredStopAtLevel=1', '-encoding', 'UTF-8',
          '-nowarn', '-Xmaxerrs', '30', '-d', 'out', 'Main.java'],
      run: (cfg, mb) => _jvm(cfg, mb, 'out', 'Main'),
      startupMs: 600,
      timeFactor: 2,
      addressSpace: (_) => null,
    ),
    ProgramLang(
      id: 'cpp',
      file: 'main.cpp',
      compile: (cfg) => [cfg.gxx, ...cppFlags, '-fdiagnostics-color=never', '-fmax-errors=20', '-I', cfg.pchDir, 'main.cpp', '-o', 'prog'],
      run: (cfg, mb) => ['./prog'],
      startupMs: 100,
      timeFactor: 1,
      addressSpace: (mb) => (mb + 64) * 1024 * 1024,
      compileAddressSpace: 2048 * 1024 * 1024,
    ),
    ProgramLang(
      id: 'python',
      file: 'main.py',
      compile: (cfg) => [cfg.python, '-I', '-B', '-m', 'py_compile', 'main.py'],
      run: (cfg, mb) => [cfg.python, '-I', '-B', 'main.py'],
      startupMs: 150,
      timeFactor: 3,
      addressSpace: (mb) => (mb + 320) * 1024 * 1024,
    ),
    ProgramLang(
      id: 'javascript',
      file: 'main.js',
      compile: (cfg) => [cfg.node, '--check', 'main.js'],
      run: (cfg, mb) => [cfg.node, '--stack-size=65500', '--max-old-space-size=$mb', 'main.js'],
      startupMs: 150,
      timeFactor: 2,
      addressSpace: (_) => null,
    ),
  ];

  static ProgramLang? byId(String id) {
    for (final l in all) {
      if (l.id == id) return l;
    }
    return null;
  }
}

/// One run of a program on one input.
class ProgramRun {
  final String stdout;
  final String stderr;
  final int exitCode;
  final bool timedOut;
  final bool outputLimit;
  final int timeMs;
  const ProgramRun(this.stdout, this.stderr, this.exitCode, this.timedOut, this.outputLimit, this.timeMs);

  bool get ok => !timedOut && !outputLimit && exitCode == 0;

  /// ok | runtime_error | time_limit | output_limit
  String get status => timedOut
      ? 'time_limit'
      : outputLimit
          ? 'output_limit'
          : exitCode == 0
              ? 'ok'
              : 'runtime_error';

  Map<String, dynamic> toJson() => {
        'status': status,
        'stdout': stdout,
        'stderr': stderr,
        'exitCode': exitCode,
        'timeMs': timeMs,
      };
}

class ProgramResult {
  final bool compileError;
  final String compileOutput;
  final List<ProgramRun> runs;
  const ProgramResult({this.compileError = false, this.compileOutput = '', this.runs = const []});
}

/// Output comparison used by course tasks: trailing spaces on each line and
/// trailing empty lines do not matter; everything else does.
String normalizeOutput(String s) {
  final lines = s.replaceAll('\r\n', '\n').split('\n').map((l) => l.trimRight()).toList();
  while (lines.isNotEmpty && lines.last.isEmpty) {
    lines.removeLast();
  }
  return lines.join('\n');
}

extension ProgramRunner on Runner {
  /// Compiles [code] once and runs it on every input in [stdins].
  Future<ProgramResult> runProgram({
    required ProgramLang lang,
    required String code,
    required List<String> stdins,
    int timeLimitMs = 2000,
    int memoryMb = 256,
    bool stopAtFirstFailure = false,
    bool Function(int index, ProgramRun run)? isFailure,
  }) {
    return withSlot(() async {
      final box = Directory('${cfg.workRoot}/p-${DateTime.now().microsecondsSinceEpoch}-${nonce()}');
      try {
        box.createSync(recursive: true);
        File('${box.path}/${lang.file}').writeAsStringSync(code);
        final cc = lang.compile(cfg);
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
          if (r.exitCode != 0 || r.timedOut) {
            var out = Runner.cleanCompilerOutput('${r.stdout}${r.stderr}');
            if (r.timedOut) out = 'Compilation timed out.\n$out';
            return ProgramResult(compileError: true, compileOutput: out);
          }
        }
        final runs = <ProgramRun>[];
        final perRun = (timeLimitMs * lang.timeFactor).round() + lang.startupMs;
        for (var i = 0; i < stdins.length; i++) {
          final r = await sandbox.run(
            lang.run(cfg, memoryMb),
            boxDir: box.path,
            stdin: stdins[i],
            limits: Limits(
              wall: Duration(milliseconds: perRun),
              addressSpace: lang.addressSpace(memoryMb),
              maxOutput: 256 * 1024,
            ),
          );
          final run = ProgramRun(
            r.stdout,
            _cleanStderr(r.stderr),
            r.exitCode,
            r.timedOut,
            r.outputLimitExceeded,
            r.wall.inMilliseconds,
          );
          runs.add(run);
          if (stopAtFirstFailure && (isFailure?.call(i, run) ?? !run.ok)) break;
        }
        return ProgramResult(runs: runs);
      } finally {
        try {
          box.deleteSync(recursive: true);
        } catch (_) {}
      }
    });
  }
}

/// JVM stack traces mention the sandbox's internals; keep the useful part.
String _cleanStderr(String s) {
  final lines = s.split('\n');
  final out = <String>[];
  for (final l in lines) {
    if (l.trimLeft().startsWith('at ') && !l.contains('Main.') && !l.contains('MainKt')) continue;
    out.add(l.replaceAll('/box/', ''));
    if (out.length > 60) break;
  }
  final text = out.join('\n').trim();
  return text.length > 8000 ? '${text.substring(0, 8000)}\n…' : text;
}
