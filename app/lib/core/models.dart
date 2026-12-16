import 'dart:convert';

typedef Loc = Map<String, String>;

Loc _loc(Object? v) => (v as Map).map((k, v) => MapEntry('$k', '$v'));

class ProblemSummary {
  final int id;
  final String slug;
  final Loc title;
  final String difficulty;
  final List<String> tags;

  const ProblemSummary({
    required this.id,
    required this.slug,
    required this.title,
    required this.difficulty,
    required this.tags,
  });

  factory ProblemSummary.fromJson(Map<String, dynamic> j) => ProblemSummary(
        id: j['id'] as int,
        slug: j['slug'] as String,
        title: _loc(j['title']),
        difficulty: j['difficulty'] as String,
        tags: (j['tags'] as List).cast<String>(),
      );
}

class ProblemIndex {
  final List<ProblemSummary> problems;
  final Map<String, Loc> tags;
  const ProblemIndex(this.problems, this.tags);

  factory ProblemIndex.fromJson(Map<String, dynamic> j) => ProblemIndex(
        [for (final p in (j['problems'] as List).cast<Map<String, dynamic>>()) ProblemSummary.fromJson(p)],
        (j['tags'] as Map).map((k, v) => MapEntry('$k', _loc(v))),
      );
}

class Param {
  final String name;
  final String type;
  const Param(this.name, this.type);
}

class Example {
  /// Parameter name → JSON text.
  final Map<String, String> input;
  final String output;
  final Loc? explanation;
  const Example(this.input, this.output, this.explanation);
}

class ProblemDetail {
  final ProblemSummary summary;
  final Loc statement;
  final List<String> constraints;
  final String functionName;
  final List<Param> params;
  final String returns;
  final List<Example> examples;
  final List<Loc> hints;
  final Loc editorial;
  final String? timeComplexity;
  final String? spaceComplexity;
  final Map<String, String> starter;
  final Map<String, String> solutions;

  const ProblemDetail({
    required this.summary,
    required this.statement,
    required this.constraints,
    required this.functionName,
    required this.params,
    required this.returns,
    required this.examples,
    required this.hints,
    required this.editorial,
    required this.timeComplexity,
    required this.spaceComplexity,
    required this.starter,
    required this.solutions,
  });

  String get slug => summary.slug;

  factory ProblemDetail.fromJson(Map<String, dynamic> j) {
    final sig = j['signature'] as Map<String, dynamic>;
    final complexity = j['complexity'] as Map<String, dynamic>?;
    return ProblemDetail(
      summary: ProblemSummary.fromJson(j),
      statement: _loc(j['statement']),
      constraints: (j['constraints'] as List).cast<String>(),
      functionName: sig['name'] as String,
      params: [
        for (final p in (sig['params'] as List).cast<Map<String, dynamic>>()) Param(p['name'] as String, p['type'] as String),
      ],
      returns: sig['returns'] as String,
      examples: [
        for (final e in (j['examples'] as List).cast<Map<String, dynamic>>())
          Example(
            (e['input'] as Map).map((k, v) => MapEntry('$k', '$v')),
            e['output'] as String,
            e['explanation'] == null ? null : _loc(e['explanation']),
          ),
      ],
      hints: [for (final h in (j['hints'] as List? ?? const [])) _loc(h)],
      editorial: _loc(j['editorial']),
      timeComplexity: complexity?['time'] as String?,
      spaceComplexity: complexity?['space'] as String?,
      starter: (j['starter'] as Map).map((k, v) => MapEntry('$k', '$v')),
      solutions: (j['solutions'] as Map).map((k, v) => MapEntry('$k', '$v')),
    );
  }
}

// ---------------------------------------------------------------- judging

class CaseResult {
  final int index;
  final String verdict;
  final Map<String, String> input;
  final String? expected;
  final String? actual;
  final String stdout;
  final String? error;
  final double? timeMs;

  const CaseResult({
    required this.index,
    required this.verdict,
    required this.input,
    this.expected,
    this.actual,
    this.stdout = '',
    this.error,
    this.timeMs,
  });

  factory CaseResult.fromJson(Map<String, dynamic> j) => CaseResult(
        index: j['index'] as int,
        verdict: j['verdict'] as String,
        input: (j['input'] as Map).map((k, v) => MapEntry('$k', '$v')),
        expected: j['expected'] as String?,
        actual: j['actual'] as String?,
        stdout: (j['stdout'] as String?) ?? '',
        error: j['error'] as String?,
        timeMs: (j['timeMs'] as num?)?.toDouble(),
      );

  Map<String, dynamic> toJson() => {
        'index': index,
        'verdict': verdict,
        'input': input,
        if (expected != null) 'expected': expected,
        if (actual != null) 'actual': actual,
        'stdout': stdout,
        if (error != null) 'error': error,
        if (timeMs != null) 'timeMs': timeMs,
      };
}

class JudgeResult {
  final String verdict;
  final int passed;
  final int total;
  final double? runtimeMs;
  final int? memoryKb;
  final String? compileOutput;
  final bool signatureError;
  final List<CaseResult> cases;

  const JudgeResult({
    required this.verdict,
    required this.passed,
    required this.total,
    this.runtimeMs,
    this.memoryKb,
    this.compileOutput,
    this.signatureError = false,
    this.cases = const [],
  });

  bool get accepted => verdict == 'accepted';

  factory JudgeResult.fromJson(Map<String, dynamic> j) => JudgeResult(
        verdict: j['verdict'] as String,
        passed: j['passed'] as int,
        total: j['total'] as int,
        runtimeMs: (j['runtimeMs'] as num?)?.toDouble(),
        memoryKb: j['memoryKb'] as int?,
        compileOutput: j['compileOutput'] as String?,
        signatureError: j['signatureError'] == true,
        cases: [for (final c in (j['cases'] as List? ?? const [])) CaseResult.fromJson(c as Map<String, dynamic>)],
      );

  Map<String, dynamic> toJson() => {
        'verdict': verdict,
        'passed': passed,
        'total': total,
        if (runtimeMs != null) 'runtimeMs': runtimeMs,
        if (memoryKb != null) 'memoryKb': memoryKb,
        if (compileOutput != null) 'compileOutput': compileOutput,
        if (signatureError) 'signatureError': true,
        'cases': [for (final c in cases) c.toJson()],
      };
}

/// One submission kept in local history.
class Submission {
  final String slug;
  final String lang;
  final String code;
  final DateTime at;
  final JudgeResult result;

  const Submission({required this.slug, required this.lang, required this.code, required this.at, required this.result});

  factory Submission.fromJson(Map<String, dynamic> j) => Submission(
        slug: j['slug'] as String,
        lang: j['lang'] as String,
        code: j['code'] as String,
        at: DateTime.fromMillisecondsSinceEpoch(j['at'] as int),
        result: JudgeResult.fromJson(j['result'] as Map<String, dynamic>),
      );

  Map<String, dynamic> toJson() => {
        'slug': slug,
        'lang': lang,
        'code': code,
        'at': at.millisecondsSinceEpoch,
        'result': result.toJson(),
      };

  String encode() => jsonEncode(toJson());
}


// ---------------------------------------------------------------- courses

/// One run of a whole program.
class ProgramOutcome {
  final bool compileError;
  final String compileOutput;

  /// ok | runtime_error | time_limit | output_limit
  final String status;
  final String stdout;
  final String stderr;
  final int timeMs;
  const ProgramOutcome(this.compileError, this.compileOutput, this.status, this.stdout, this.stderr, this.timeMs);

  factory ProgramOutcome.fromJson(Map<String, dynamic> j) {
    final r = j['run'] as Map<String, dynamic>? ?? const {};
    return ProgramOutcome(
      j['compileError'] as bool? ?? false,
      j['compileOutput'] as String? ?? '',
      r['status'] as String? ?? 'ok',
      r['stdout'] as String? ?? '',
      r['stderr'] as String? ?? '',
      r['timeMs'] as int? ?? 0,
    );
  }
}

/// Result of checking a course task.
class TaskReport {
  /// accepted | wrong_answer | runtime_error | time_limit | output_limit | compile_error | rule
  final String verdict;
  final int passed;
  final int total;
  final String compileOutput;
  final String? rule;
  final int? failedIndex;
  final bool failedHidden;
  final String? input;
  final String? expected;
  final String actual;
  final String stderr;
  const TaskReport({
    required this.verdict,
    required this.passed,
    required this.total,
    this.compileOutput = '',
    this.rule,
    this.failedIndex,
    this.failedHidden = false,
    this.input,
    this.expected,
    this.actual = '',
    this.stderr = '',
  });

  bool get accepted => verdict == 'accepted';

  factory TaskReport.fromJson(Map<String, dynamic> j) {
    final f = j['failed'] as Map<String, dynamic>?;
    final rule = j['rule'] as Map?;
    return TaskReport(
      verdict: j['verdict'] as String,
      passed: j['passed'] as int? ?? 0,
      total: j['total'] as int? ?? 0,
      compileOutput: j['compileOutput'] as String? ?? '',
      rule: rule == null ? null : '${rule['uz'] ?? rule.values.first}',
      failedIndex: f?['index'] as int?,
      failedHidden: f?['hidden'] as bool? ?? false,
      input: f?['input'] as String?,
      expected: f?['expected'] as String?,
      actual: f?['actual'] as String? ?? '',
      stderr: f?['stderr'] as String? ?? '',
    );
  }
}
