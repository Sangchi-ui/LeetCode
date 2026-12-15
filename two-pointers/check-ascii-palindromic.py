class Solution:
    def isPalindromic(self, s: str) -> bool:
        binary_str = ""
        for ch in s:
            ascii_val = ord(ch)
            binary_str += f"{ascii_val:08b}"
        return binary_str == binary_str[::-1]