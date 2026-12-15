class Solution:

  def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
    stack = []
    hashmap = {}
    for current in reversed(nums2):
      while stack and stack[-1] <= current:
        stack.pop()
      if not stack:
        hashmap[current] = -1
      else:
        hashmap[current] = stack[-1]
      stack.append(current)
    return [hashmap[num] for num in nums1]