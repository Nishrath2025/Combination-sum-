class Solution:
    def combinationSum(self, candidates, target):
        res = []

        def backtrack(start, path, total):
            # Base case: Found a valid combination
            if total == target:
                res.append(path[:])
                return
            # Base case: Sum exceeded target
            if total > target:
                return

            for i in range(start, len(candidates)):
                # Choose candidates[i]
                path.append(candidates[i])
                # Since we can reuse the same number, pass `i` instead of `i+1`
                backtrack(i, path, total + candidates[i])
                # Undo the choice
                path.pop()

        backtrack(0, [], 0)
        return res
