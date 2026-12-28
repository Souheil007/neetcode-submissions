class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        subset = []

        def is_valid(s):
            balance = 0
            for ch in s:
                balance += 1 if ch == "(" else -1
                if balance < 0:
                    return False
            return balance == 0

        def dfs():
            if len(subset) == 2 * n:
                if is_valid(subset):
                    res.append("".join(subset))
                return

            subset.append("(")
            dfs()
            subset.pop()

            subset.append(")")
            dfs()
            subset.pop()

        dfs()
        return res