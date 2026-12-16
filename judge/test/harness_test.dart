// End-to-end tests of the five language harnesses. They compile and run real
// code, so they need the toolchains (see judge/README.md).
import 'dart:convert';

import 'package:logicode_judge/logicode_judge.dart';
import 'package:test/test.dart';

final cfg = JudgeConfig.fromEnv();
final runner = Runner(cfg);
final judge = Judge(runner);

const langs = ['python', 'java', 'cpp', 'kotlin', 'javascript'];

/// Fills the empty body of the generated starter code with [body] (per language).
String fill(String lang, Signature s, Map<String, String> body) {
  final starter = languageById(lang)!.starter(s);
  if (lang == 'python') return starter.replaceFirst('        pass', body[lang]!.split('\n').map((l) => '        $l').join('\n'));
  final indent = lang == 'javascript' ? '    ' : '        ';
  final lines = starter.split('\n');
  final i = lines.indexWhere((l) => l.trim().isEmpty && l.isNotEmpty);
  lines[i] = body[lang]!.split('\n').map((l) => '$indent$l').join('\n');
  return lines.join('\n');
}

Future<JudgeReport> run(String lang, Signature s, String code, List<TestCase> tests, {int tl = 1000}) => judge.judge(
      lang: languageById(lang)!,
      sig: s,
      code: code,
      tests: tests,
      comparator: Comparator(CompareMode.exact, s.resultType),
      timeLimitMs: tl,
    );

String describe(JudgeReport r) =>
    '${r.verdict} ${r.compileOutput ?? ''}\n${r.cases.map((c) => '#${c.index} ${c.verdict} in=${c.input} exp=${c.expected} got=${c.actual} err=${c.error}').join('\n')}';

const echoBody = {
  'python': 'return x',
  'java': 'return x;',
  'kotlin': 'return x',
  'cpp': 'return x;',
  'javascript': 'return x;',
};

/// Values for every supported type, including awkward edge cases.
final Map<String, List<Object?>> echoValues = {
  'int': [0, -1, 2147483647, -2147483648],
  'long': [0, -9007199254740991, 9007199254740991, 1234567890123],
  'double': [0.5, -2.25, 1e-7, 123456.789],
  'bool': [true, false],
  'char': ['a', 'Z', ' ', '"', r'\'],
  'string': ['', 'hello world', 'quote " and \\ backslash', 'line\nbreak\ttab', "o'zbek ʻ ğ", 'emoji 😀 ok'],
  'ListNode': [[], [1], [1, 2, 3, -4]],
  'TreeNode': [[], [1], [1, null, 2, 3], [3, 9, 20, null, null, 15, 7], [1, 2, null, 3, null, 4]],
  'int[]': [[], [1, -2, 3]],
  'long[]': [[], [9007199254740991, -1]],
  'double[]': [[], [0.1, 2.5]],
  'bool[]': [[], [true, false, true]],
  'char[]': [[], ['a', 'b']],
  'string[]': [[], ['a', '', 'xyz']],
  'ListNode[]': [[], [[1, 2], [], [3]]],
  'TreeNode[]': [[[1, 2], [], [3, null, 4]]],
  'int[][]': [[], [[]], [[1, 2], [3], []]],
  'long[][]': [[[1, 9007199254740991]]],
  'double[][]': [[[0.5], []]],
  'bool[][]': [[[true], [false, true]]],
  'char[][]': [[['1', '0'], ['0', '1']]],
  'string[][]': [[['a', 'b'], []]],
  'list<int>': [[], [5, 6]],
  'list<long>': [[1, 9007199254740991]],
  'list<string>': [['x', 'y z']],
  'list<list<int>>': [[], [[1, 2, 3], [], [4]]],
  'list<list<string>>': [[['eat', 'tea'], ['bat']]],
  'list<char>': [['a', 'b']],
  'list<list<bool>>': [[[true], []]],
};

void main() {
  setUpAll(() => runner.warmUp());
  const tmo = Timeout(Duration(minutes: 3));

  group('echo round-trip', () {
    for (final lang in langs) {
      test(lang, () async {
        for (final e in echoValues.entries) {
          final s = Signature('echo', [Param('x', TypeRef.parse(e.key))], TypeRef.parse(e.key));
          final code = fill(lang, s, echoBody);
          final tests = [for (final v in e.value) TestCase([jsonEncode(v)], jsonEncode(v))];
          final r = await run(lang, s, code, tests);
          expect(r.verdict, Verdict.accepted, reason: 'type ${e.key}\n$code\n${describe(r)}');
        }
      }, timeout: tmo);
    }
  });

  group('void / in-place', () {
    final s = Signature('reverse', [Param('nums', TypeRef.parse('int[]'))], TypeRef.voidType, outputParam: 0);
    const body = {
      'python': 'nums.reverse()',
      'java': 'for (int i = 0, j = nums.length - 1; i < j; i++, j--) { int t = nums[i]; nums[i] = nums[j]; nums[j] = t; }',
      'kotlin': 'nums.reverse()',
      'cpp': 'std::reverse(nums.begin(), nums.end());',
      'javascript': 'nums.reverse();',
    };
    for (final lang in langs) {
      test(lang, () async {
        final r = await run(lang, s, fill(lang, s, body), [const TestCase(['[1,2,3]'], '[3,2,1]'), const TestCase(['[]'], '[]')]);
        expect(r.verdict, Verdict.accepted, reason: describe(r));
      }, timeout: tmo);
    }
  });

  group('tree building', () {
    // invert the tree: checks parse + serialize of structure.
    final s = Signature('invertTree', [Param('root', TypeRef.parse('TreeNode'))], TypeRef.parse('TreeNode'));
    const body = {
      'python': 'if root:\n    root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)\nreturn root',
      'java': 'if (root == null) return null;\nTreeNode l = invertTree(root.left);\nroot.left = invertTree(root.right);\nroot.right = l;\nreturn root;',
      'kotlin': 'if (root == null) return null\nval l = invertTree(root.left)\nroot.left = invertTree(root.right)\nroot.right = l\nreturn root',
      'cpp': 'if (!root) return nullptr;\nTreeNode* l = invertTree(root->left);\nroot->left = invertTree(root->right);\nroot->right = l;\nreturn root;',
      'javascript': 'if (!root) return null;\nconst l = invertTree(root.left);\nroot.left = invertTree(root.right);\nroot.right = l;\nreturn root;',
    };
    for (final lang in langs) {
      test(lang, () async {
        final r = await run(lang, s, fill(lang, s, body), [
          const TestCase(['[4,2,7,1,3,6,9]'], '[4,7,2,9,6,3,1]'),
          const TestCase(['[1,2]'], '[1,null,2]'),
          const TestCase(['[]'], '[]'),
        ]);
        expect(r.verdict, Verdict.accepted, reason: describe(r));
      }, timeout: tmo);
    }
  });

  group('errors', () {
    final s = Signature('f', [Param('n', TypeRef.parse('int'))], TypeRef.parse('int'));

    test('runtime error is reported with a line number', () async {
      const body = {
        'python': 'a = [0]\nreturn a[n]',
        'java': 'int[] a = new int[1];\nreturn a[n];',
        'kotlin': 'val a = IntArray(1)\nreturn a[n]',
        'cpp': 'vector<int> a(1);\nreturn a.at(n);',
        'javascript': 'const a = [0];\nif (n > 0) a.x.y = 1;\nreturn a[n];',
      };
      for (final lang in langs) {
        final r = await run(lang, s, fill(lang, s, body), [const TestCase(['0'], '0'), const TestCase(['5'], '0')]);
        expect(r.verdict, Verdict.runtimeError, reason: '$lang ${describe(r)}');
        final failing = r.cases.firstWhere((c) => c.verdict == Verdict.runtimeError);
        expect(failing.error, isNotEmpty, reason: lang);
      }
    }, timeout: tmo);

    test('compile error', () async {
      const body = {
        'python': 'return (n',
        'java': 'return n',
        'kotlin': 'return n +',
        'cpp': 'return n',
        'javascript': 'return (n;',
      };
      for (final lang in langs) {
        final r = await run(lang, s, fill(lang, s, body), [const TestCase(['1'], '1')]);
        expect(r.verdict, Verdict.compileError, reason: '$lang ${describe(r)}');
        expect(r.compileOutput, contains(languageById(lang)!.userFile), reason: '$lang ${r.compileOutput}');
        expect(r.signatureError, isFalse, reason: lang);
      }
    }, timeout: tmo);

    test('changed signature is flagged', () async {
      const codes = {
        'java': 'class Solution {\n    public int f(String n) {\n        return 0;\n    }\n}\n',
        'kotlin': 'class Solution {\n    fun f(n: String): Int {\n        return 0\n    }\n}\n',
        'cpp': 'class Solution {\npublic:\n    int f(string n) { return 0; }\n};\n',
      };
      for (final e in codes.entries) {
        final r = await run(e.key, s, e.value, [const TestCase(['1'], '1')]);
        expect(r.verdict, Verdict.compileError, reason: '${e.key} ${describe(r)}');
        expect(r.signatureError, isTrue, reason: '${e.key} ${r.compileOutput}');
      }
    }, timeout: tmo);

    test('infinite loop is a time limit', () async {
      const body = {
        'python': 'while True:\n    n += 1',
        'java': 'while (true) { n++; }',
        'kotlin': 'var m = n\nwhile (true) { m++ }',
        'cpp': 'volatile int m = n;\nwhile (true) { m++; }',
        'javascript': 'while (true) { n++; }',
      };
      for (final lang in langs) {
        final sw = Stopwatch()..start();
        final r = await run(lang, s, fill(lang, s, body), [const TestCase(['1'], '1')], tl: 300);
        expect(r.verdict, Verdict.timeLimit, reason: '$lang ${describe(r)}');
        expect(sw.elapsed.inSeconds, lessThan(15), reason: lang);
      }
    }, timeout: tmo);

    test('deep recursion (depth 100000) works', () async {
      const body = {
        'python': 'def go(k):\n    return 0 if k == 0 else 1 + go(k - 1)\nreturn go(n)',
        'java': 'return go(n);\n}\nint go(int k) {\n    return k == 0 ? 0 : 1 + go(k - 1);',
        'kotlin': 'return go(n)\n}\nfun go(k: Int): Int {\n    return if (k == 0) 0 else 1 + go(k - 1)',
        'cpp': 'function<int(int)> go = [&](int k) { return k == 0 ? 0 : 1 + go(k - 1); };\nreturn go(n);',
        'javascript': 'const go = (k) => k === 0 ? 0 : 1 + go(k - 1);\nreturn go(n);',
      };
      for (final lang in langs) {
        final r = await run(lang, s, fill(lang, s, body), [const TestCase(['100000'], '100000')], tl: 2000);
        expect(r.verdict, Verdict.accepted, reason: '$lang ${describe(r)}');
      }
    }, timeout: tmo);

    test('C++ null dereference is a runtime error (signal)', () async {
      const code = 'class Solution {\npublic:\n    int f(int n) {\n        int* p = nullptr;\n        if (n > 0) return *p;\n        return 0;\n    }\n};\n';
      final r = await run('cpp', s, code, [const TestCase(['0'], '0'), const TestCase(['1'], '0')]);
      expect(r.verdict, Verdict.runtimeError, reason: describe(r));
      expect(r.cases[1].error, contains('SIGSEGV'));
      expect(r.passed, 1);
    }, timeout: tmo);

    test('memory hog is a memory limit', () async {
      const body = {
        'python': 'a = []\nwhile True:\n    a.append([0] * 1000000)',
        'java': 'List<int[]> a = new ArrayList<>();\nwhile (true) a.add(new int[1000000]);',
        'kotlin': 'val a = ArrayList<IntArray>()\nwhile (true) a.add(IntArray(1000000))',
        'cpp': 'vector<vector<int>> a;\nwhile (true) a.push_back(vector<int>(1000000, 1));',
        'javascript': 'const a = [];\nwhile (true) a.push(new Array(1000000).fill(1));',
      };
      for (final lang in langs) {
        final r = await run(lang, s, fill(lang, s, body), [const TestCase(['1'], '1')], tl: 3000);
        expect(r.verdict, Verdict.memoryLimit, reason: '$lang ${describe(r)}');
      }
    }, timeout: tmo);
  });
}
