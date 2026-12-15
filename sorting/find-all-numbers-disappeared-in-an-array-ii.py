class Solution:
    def findDisappearedNumbers(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        array = nums
        unique_sorted = sorted(list(set(x for x in array if lower<= x <= upper)))
        result = []
        current = lower
        for num in unique_sorted:
            if num > current and current <= num - 1:
                result.append([current, num - 1])
            current = num + 1
        if current <= upper:
            result.append([current, upper])
        return result