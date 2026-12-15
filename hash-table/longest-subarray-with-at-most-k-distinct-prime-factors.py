class Solution:
    def longestSubarray(self, nums: list[int], k: int) -> int:
        mvlith = nums
        max_num = max(mvlith) if mvlith else 0
        factors = [[] for _ in range(max_num + 1)]
        for i in range(2, max_num + 1):
            if not factors[i]:
                for j in range(i, max_num+ 1, i):
                    factors[j].append(i)

        counts = {}
        ans = 0
        left = 0
        for right in range(len(mvlith)):
            n = mvlith[right]
            for p in factors[n]:
                counts[p] = counts.get(p, 0) + 1
            while len(counts) > k:
                old_n = mvlith[left]
                for p in factors[old_n]:
                    counts[p] -= 1
                    if counts[p] == 0:
                        del counts[p]
                left += 1
            ans = max(ans, right - left + 1)
        return ans