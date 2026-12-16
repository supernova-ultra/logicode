import 'dart:convert';
import 'dart:io';

import 'program.dart';
import 'runner.dart';

/// A rule on the source of a course task: a pattern that must (or must not)
/// appear, with the message shown when the rule is broken.
class CodeRule {
  final RegExp re;
  final bool must;
  final Map<String, String> message;
  CodeRule(this.re, this.must, this.message);

  factory CodeRule.fromJson(Map<String, dynamic> j) => CodeRule(
        RegExp(j['re'] as String, multiLine: true),
        j['must'] as bool,
        (j['msg'] as Map).map((k, v) => MapEntry('$k', '$v')),
      );

  Map<String, dynamic> toJson() => {'re': re.pattern, 'must': must, 'msg': message};
}

class TaskTest {
  final String input;
  final String output;
  const TaskTest(this.input, this.output);
}

/// A practice task of a course lesson, as the judge stores it.
class CourseTask {
  final String id;
  final String language;
  final List<TaskTest> tests;

  /// The first [shown] tests are examples: the learner may see them in full.
  final int shown;
  final int timeLimitMs;
  final List<CodeRule> rules;

  CourseTask({
    required this.id,
    required this.language,
    required this.tests,
    required this.shown,
    required this.timeLimitMs,
    required this.rules,
  });

  factory CourseTask.fromJson(Map<String, dynamic> j) => CourseTask(
        id: j['id'] as String,
        language: j['language'] as String,
        tests: [for (final t in (j['tests'] as List).cast<Map>()) TaskTest('${t['in']}', '${t['out']}')],
        shown: j['shown'] as int,
        timeLimitMs: j['timeLimitMs'] as int? ?? 2000,
        rules: [for (final r in (j['rules'] as List? ?? const []).cast<Map<String, dynamic>>()) CodeRule.fromJson(r)],
      );

  static CourseTask load(String path) => CourseTask.fromJson(jsonDecode(File(path).readAsStringSync()) as Map<String, dynamic>);

  Map<String, dynamic> toJson() => {
        'id': id,
        'language': language,
        'shown': shown,
        'timeLimitMs': timeLimitMs,
        'rules': [for (final r in rules) r.toJson()],
        'tests': [for (final t in tests) {'in': t.input, 'out': t.output}],
      };
}

/// Comments and string contents removed, so rules only see real code.
String stripCommentsAndStrings(String code) {
  return code
      .replaceAll(RegExp(r'"""[\s\S]*?"""'), '""')
      .replaceAll(RegExp(r'"(?:\\.|[^"\\\n])*"'), '""')
      .replaceAll(RegExp(r"'(?:\\.|[^'\\\n])*'"), "''")
      .replaceAll(RegExp(r'/\*[\s\S]*?\*/'), ' ')
      .replaceAll(RegExp(r'//[^\n]*'), ' ');
}

/// Checks [code] against [task]. The report is what the app shows:
///   verdict: accepted | wrong_answer | runtime_error | time_limit |
///            output_limit | compile_error | rule
Future<Map<String, dynamic>> checkCourseTask(Runner runner, CourseTask task, String code) async {
  final bare = stripCommentsAndStrings(code);
  for (final r in task.rules) {
    if (r.re.hasMatch(bare) != r.must) {
      return {'verdict': 'rule', 'rule': r.message, 'passed': 0, 'total': task.tests.length};
    }
  }
  final lang = ProgramLang.byId(task.language)!;
  final res = await runner.runProgram(
    lang: lang,
    code: code,
    stdins: [for (final t in task.tests) t.input],
    timeLimitMs: task.timeLimitMs,
    stopAtFirstFailure: true,
    isFailure: (i, run) => !run.ok || normalizeOutput(run.stdout) != normalizeOutput(task.tests[i].output),
  );
  if (res.compileError) {
    return {'verdict': 'compile_error', 'compileOutput': res.compileOutput, 'passed': 0, 'total': task.tests.length};
  }
  var passed = 0;
  for (var i = 0; i < res.runs.length; i++) {
    final run = res.runs[i];
    final t = task.tests[i];
    final same = normalizeOutput(run.stdout) == normalizeOutput(t.output);
    if (run.ok && same) {
      passed++;
      continue;
    }
    final verdict = run.ok ? 'wrong_answer' : run.status;
    final hidden = i >= task.shown;
    String cut(String s) => s.length > 4000 ? '${s.substring(0, 4000)}\n…' : s;
    return {
      'verdict': verdict,
      'passed': passed,
      'total': task.tests.length,
      'failed': {
        'index': i,
        'hidden': hidden,
        // Hidden tests still show what went wrong for small inputs, which is
        // what a learner needs; long ones stay hidden.
        if (!hidden || t.input.length <= 200) 'input': t.input,
        if (!hidden || t.output.length <= 200) 'expected': t.output,
        'actual': cut(run.stdout),
        'stderr': cut(run.stderr),
        'timeMs': run.timeMs,
      },
    };
  }
  final maxMs = res.runs.fold<int>(0, (m, r) => r.timeMs > m ? r.timeMs : m);
  return {'verdict': 'accepted', 'passed': passed, 'total': task.tests.length, 'timeMs': maxMs};
}
