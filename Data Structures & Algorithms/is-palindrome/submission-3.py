class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned_text = [char for char in s if char.isalnum()]

        return ''.join(cleaned_text).lower() == ''.join(cleaned_text).lower()[::-1]