import 'dart:convert';
import 'dart:io';

import 'compare.dart';
import 'judge.dart';
import 'types.dart';

const difficulties = ['beginner', 'easy', 'medium', 'hard'];

/// The judge's view of a built problem (`data/problems/<slug>.json`).
class JudgeProblem {
  final int id;
  final String slug;
  final Signature signature;
  final CompareMode compare;
  final int timeLimitMs;
  final int memoryMb;
  final List<TestCase> examples;

  /// Reference Python solution, used to compute answers for custom input.
  final String referencePython;
  final String testsPath;

  JudgeProblem({
    required this.id,
    required this.slug,
    required this.signature,
    required this.compare,
    required this.timeLimitMs,
    required this.memoryMb,
    required this.examples,
    required this.referencePython,
    required this.testsPath,
  });

  Comparator get comparator => Comparator(compare, signature.resultType);

  Map<String, dynamic> toJson() => {
        'id': id,
        'slug': slug,
        'signature': signature.toJson(),
        'compare': compare.name,
        'timeLimitMs': timeLimitMs,
        'memoryMb': memoryMb,
        'examples': [
          for (final e in examples) {'input': e.input, 'expected': e.expected},
        ],
        'referencePython': referencePython,
      };

  static JudgeProblem load(String metaPath) {
    final j = jsonDecode(File(metaPath).readAsStringSync()) as Map<String, dynamic>;
    return JudgeProblem(
      id: j['id'] as int,
      slug: j['slug'] as String,
      signature: Signature.fromJson(j['signature'] as Map<String, dynamic>),
      compare: parseCompareMode(j['compare'] as String?),
      timeLimitMs: j['timeLimitMs'] as int,
      memoryMb: j['memoryMb'] as int,
      examples: [
        for (final e in (j['examples'] as List).cast<Map<String, dynamic>>())
          TestCase((e['input'] as List).cast<String>(), e['expected'] as String?),
      ],
      referencePython: j['referencePython'] as String,
      testsPath: metaPath.replaceFirst(RegExp(r'\.json$'), '.tests.jsonl'),
    );
  }

  /// All hidden tests (examples included), read from disk on demand.
  List<TestCase> loadTests() {
    final out = <TestCase>[];
    for (final line in File(testsPath).readAsLinesSync()) {
      if (line.isEmpty) continue;
      final j = jsonDecode(line) as Map<String, dynamic>;
      out.add(TestCase((j['in'] as List).cast<String>(), j['out'] as String));
    }
    return out;
  }
}
