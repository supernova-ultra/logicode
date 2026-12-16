import 'package:logicode_judge/logicode_judge.dart';
import 'package:test/test.dart';

final cfg = JudgeConfig.fromEnv();
final runner = Runner(cfg);
final judge = Judge(runner);

Signature sig(String name, List<(String, String)> params, String ret, {int? out}) => Signature(
      name,
      [for (final p in params) Param(p.$1, TypeRef.parse(p.$2))],
      TypeRef.parse(ret, allowVoid: true),
      outputParam: out,
    );

Future<JudgeReport> run(String lang, Signature s, String code, List<TestCase> tests,
    {CompareMode mode = CompareMode.exact, int tl = 1000}) {
  return judge.judge(
    lang: languageById(lang)!,
    sig: s,
    code: code,
    tests: tests,
    comparator: Comparator(mode, s.resultType),
    timeLimitMs: tl,
  );
}

void main() {
  setUpAll(() => runner.warmUp());

  group('two sum', () {
    final s = sig('twoSum', [('nums', 'int[]'), ('target', 'int')], 'int[]');
    final tests = [
      const TestCase(['[2,7,11,15]', '9'], '[0,1]'),
      const TestCase(['[3,2,4]', '6'], '[1,2]'),
      const TestCase(['[3,3]', '6'], '[0,1]'),
    ];
    final codes = {
      'python': '''
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, x in enumerate(nums):
            if target - x in seen:
                print("found", i)
                return [seen[target - x], i]
            seen[x] = i
''',
      'java': '''
class Solution {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> seen = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            Integer j = seen.get(target - nums[i]);
            if (j != null) { System.out.println("found " + i); return new int[]{j, i}; }
            seen.put(nums[i], i);
        }
        return new int[0];
    }
}
''',
      'kotlin': '''
class Solution {
    fun twoSum(nums: IntArray, target: Int): IntArray {
        val seen = HashMap<Int, Int>()
        for ((i, x) in nums.withIndex()) {
            val j = seen[target - x]
            if (j != null) { println("found " + i); return intArrayOf(j, i) }
            seen[x] = i
        }
        return intArrayOf()
    }
}
''',
      'cpp': '''
class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> seen;
        for (int i = 0; i < (int)nums.size(); i++) {
            auto it = seen.find(target - nums[i]);
            if (it != seen.end()) { cout << "found " << i << endl; return {it->second, i}; }
            seen[nums[i]] = i;
        }
        return {};
    }
};
''',
      'javascript': '''
var twoSum = function(nums, target) {
    const seen = new Map();
    for (let i = 0; i < nums.length; i++) {
        if (seen.has(target - nums[i])) { console.log("found", i); return [seen.get(target - nums[i]), i]; }
        seen.set(nums[i], i);
    }
    return [];
};
''',
    };
    for (final e in codes.entries) {
      test(e.key, () async {
        final r = await run(e.key, s, e.value, tests);
        expect(r.verdict, Verdict.accepted, reason: '${r.compileOutput} ${r.cases.map((c) => '${c.verdict} ${c.actual} ${c.error}')}');
        expect(r.passed, 3);
        expect(r.cases[1].stdout.trim(), 'found 2');
      }, timeout: const Timeout(Duration(minutes: 1)));
    }
  });
}
