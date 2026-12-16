import 'dart:convert';

import 'compare.dart';
import 'lang/languages.dart';
import 'runner.dart';
import 'types.dart';

/// Final verdicts, also used by the app.
abstract final class Verdict {
  static const accepted = 'accepted';
  static const wrongAnswer = 'wrong_answer';
  static const timeLimit = 'time_limit';
  static const memoryLimit = 'memory_limit';
  static const runtimeError = 'runtime_error';
  static const compileError = 'compile_error';
  static const outputLimit = 'output_limit';
  static const internalError = 'internal_error';
}

/// A test the judge knows the answer to.
class TestCase {
  /// One single-line JSON value per parameter.
  final List<String> input;

  /// Expected JSON, or null when unknown (custom input without reference).
  final String? expected;
  const TestCase(this.input, this.expected);
}

class CaseReport {
  final int index;
  final String verdict;
  final List<String> input;
  final String? expected;
  final String? actual;
  final String stdout;
  final String? error;
  final double? timeMs;

  CaseReport({
    required this.index,
    required this.verdict,
    required this.input,
    this.expected,
    this.actual,
    this.stdout = '',
    this.error,
    this.timeMs,
  });

  Map<String, dynamic> toJson({required List<Param> params, int truncate = 4096}) => {
        'index': index,
        'verdict': verdict,
        'input': {
          for (var i = 0; i < params.length && i < input.length; i++) params[i].name: _cut(input[i], truncate),
        },
        if (expected != null) 'expected': _cut(expected!, truncate),
        if (actual != null) 'actual': _cut(actual!, truncate),
        'stdout': stdout,
        if (error != null) 'error': error,
        if (timeMs != null) 'timeMs': timeMs,
      };

  static String _cut(String s, int max) => s.length <= max ? s : '${s.substring(0, max)}…';
}

class JudgeReport {
  final String verdict;
  final int passed;
  final int total;
  final double? runtimeMs;
  final int? memoryKb;
  final String? compileOutput;
  final bool signatureError;
  final List<CaseReport> cases;
  final String? message;

  JudgeReport({
    required this.verdict,
    required this.passed,
    required this.total,
    this.runtimeMs,
    this.memoryKb,
    this.compileOutput,
    this.signatureError = false,
    this.cases = const [],
    this.message,
  });

  Map<String, dynamic> toJson(List<Param> params, {int truncate = 4096}) => {
        'verdict': verdict,
        'passed': passed,
        'total': total,
        if (runtimeMs != null) 'runtimeMs': runtimeMs,
        if (memoryKb != null) 'memoryKb': memoryKb,
        if (compileOutput != null) 'compileOutput': compileOutput,
        if (signatureError) 'signatureError': true,
        if (message != null) 'message': message,
        'cases': [for (final c in cases) c.toJson(params: params, truncate: truncate)],
      };
}

/// Turns raw harness results into verdicts.
class Judge {
  final Runner runner;
  Judge(this.runner);

  /// Runs [code] on [tests]. With [stopAtFirstFailure] (submit) only the first
  /// failing case is reported; otherwise every case is.
  Future<JudgeReport> judge({
    required Language lang,
    required Signature sig,
    required String code,
    required List<TestCase> tests,
    required Comparator comparator,
    required int timeLimitMs,
    int memoryMb = 256,
    bool stopAtFirstFailure = false,
  }) async {
    final exec = await runner.execute(
      lang: lang,
      sig: sig,
      code: code,
      tests: [for (final t in tests) t.input],
      timeLimitMs: timeLimitMs,
      memoryMb: memoryMb,
    );
    return assess(exec,
        lang: lang,
        tests: tests,
        comparator: comparator,
        timeLimitMs: timeLimitMs,
        memoryMb: memoryMb,
        stopAtFirstFailure: stopAtFirstFailure);
  }

  JudgeReport assess(
    ExecResult exec, {
    required Language lang,
    required List<TestCase> tests,
    required Comparator comparator,
    required int timeLimitMs,
    required int memoryMb,
    required bool stopAtFirstFailure,
  }) {
    if (exec.compileError) {
      return JudgeReport(
        verdict: Verdict.compileError,
        passed: 0,
        total: tests.length,
        compileOutput: exec.compileOutput,
        signatureError: exec.signatureError,
      );
    }
    if (exec.fatal != null) {
      return JudgeReport(
        verdict: Verdict.runtimeError,
        passed: 0,
        total: tests.length,
        cases: [
          CaseReport(index: 0, verdict: Verdict.runtimeError, input: tests.first.input, error: exec.fatal),
        ],
      );
    }

    final perTestUs = (timeLimitMs * lang.timeFactor * 1000).round();
    final reports = <CaseReport>[];
    var passed = 0;
    String? overall;
    double maxMs = 0;

    for (var i = 0; i < tests.length; i++) {
      final t = tests[i];
      final c = i < exec.cases.length ? exec.cases[i] : null;
      String verdict;
      String? error;
      String? actual;
      double? ms;
      if (c == null) {
        // Never started because an earlier test failed fatally.
        break;
      }
      ms = c.timeUs == null ? null : c.timeUs! / 1000.0;
      switch (c.status) {
        case 'ok':
          actual = c.output;
          if (c.timeUs! > perTestUs) {
            verdict = Verdict.timeLimit;
          } else if (t.expected == null) {
            verdict = Verdict.accepted; // nothing to compare with
          } else {
            verdict = comparator.matches(t.expected!, c.output!) ? Verdict.accepted : Verdict.wrongAnswer;
          }
        case 'err':
          verdict = Verdict.runtimeError;
          error = c.error;
          if (c.timeUs != null && c.timeUs! > perTestUs) verdict = Verdict.timeLimit;
        case 'mle':
          verdict = Verdict.memoryLimit;
        case 'sig':
          final sig = int.tryParse(c.error ?? '') ?? 0;
          verdict = Verdict.runtimeError;
          error = _signalText(sig);
        default: // missing: the process died or was killed while running this test
          if (exec.outputLimit) {
            verdict = Verdict.outputLimit;
          } else if (exec.timedOut) {
            verdict = Verdict.timeLimit;
          } else if (_looksLikeOom(exec)) {
            verdict = Verdict.memoryLimit;
          } else {
            verdict = Verdict.runtimeError;
            error = _crashText(exec);
          }
      }
      if (verdict == Verdict.accepted) {
        passed++;
        if (ms != null && ms > maxMs) maxMs = ms;
      }
      final report = CaseReport(
        index: i,
        verdict: verdict,
        input: t.input,
        expected: t.expected,
        actual: actual,
        stdout: c.stdout,
        error: error,
        timeMs: ms,
      );
      if (verdict != Verdict.accepted) {
        overall ??= verdict;
        if (stopAtFirstFailure) {
          reports.add(report);
          break;
        }
      }
      if (!stopAtFirstFailure) reports.add(report);
      if (c.status == 'missing') break;
    }

    if (!stopAtFirstFailure) {
      // Tests that never ran (after a crash) are listed as not executed.
      for (var i = reports.length; i < tests.length; i++) {
        reports.add(CaseReport(index: i, verdict: 'not_run', input: tests[i].input, expected: tests[i].expected));
      }
    }

    return JudgeReport(
      verdict: overall ?? Verdict.accepted,
      passed: passed,
      total: tests.length,
      runtimeMs: overall == null ? double.parse(maxMs.toStringAsFixed(2)) : null,
      memoryKb: exec.memoryKb,
      cases: reports,
    );
  }

  static bool _looksLikeOom(ExecResult e) =>
      e.stderr.contains('heap out of memory') ||
      e.stderr.contains('OutOfMemoryError') ||
      e.stderr.contains('MemoryError') ||
      e.stderr.contains('std::bad_alloc');

  static String _crashText(ExecResult e) {
    final code = e.exitCode;
    final tail = e.stderr.trim();
    if (code > 128 && code < 160) return _signalText(code - 128);
    if (code < 0) return _signalText(-code);
    return tail.isEmpty ? 'Process exited with code $code' : tail;
  }

  static String _signalText(int sig) => switch (sig) {
        11 => 'Segmentation fault (SIGSEGV): invalid memory access — e.g. index out of range, '
            'null pointer, or too deep recursion',
        8 => 'Floating point exception (SIGFPE): e.g. integer division by zero',
        6 => 'Aborted (SIGABRT): e.g. failed assertion or invalid container operation',
        7 => 'Bus error (SIGBUS)',
        4 => 'Illegal instruction (SIGILL)',
        9 => 'Killed (SIGKILL)',
        _ => 'Terminated by signal $sig',
      };
}

/// Encodes test values as single-line JSON exactly the way harnesses expect.
String encodeValue(Object? v) => jsonEncode(v);
