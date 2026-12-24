class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        letters_1 = {}
        letters_2 = {}

        for i in range(len(s)):
            letters_1[s[i]] = letters_1.get(s[i], 0) + 1
            letters_2[t[i]] = letters_2.get(t[i], 0) + 1

        if letters_1 == letters_2:
            return True
        return False