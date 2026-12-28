import string

class Solution:
    def encode(self, strs: list[str]) -> str:
        if not strs:
            return chr(258)
        encoded = 'ع'.join(strs)
        return encoded
    def decode(self, s: str):
        if s == chr(258):
            return []
        decoded = s.split('ع')

        return decoded
