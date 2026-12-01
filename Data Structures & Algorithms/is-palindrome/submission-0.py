class Solution:
    def isPalindrome(self, s: str) -> bool:
        alphanumeric = set('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789')
        left, right = 0, len(s) - 1

        while left <= right:
            while left < right and (s[left] not in alphanumeric):
                left += 1
            while left < right and (s[right] not in alphanumeric):
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True