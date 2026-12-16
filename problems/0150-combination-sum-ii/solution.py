class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        c = sorted(candidates)
        answer, path = [], []

        def dfs(start, left):
            if left == 0:
                answer.append(path[:])
                return
            for i in range(start, len(c)):
                if c[i] > left:
                    break
                if i > start and c[i] == c[i - 1]:
                    continue
                path.append(c[i])
                dfs(i + 1, left - c[i])
                path.pop()

        dfs(0, target)
        return answer
