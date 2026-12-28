import string

class Solution:
    def encode(self, strs: list[str]) -> str:

        self.strs = strs

        list_of_encoding = []

        chars = list(string.ascii_letters)

        stoi = {}

        for i in range(len(chars) - 1):
            stoi[chars[i]] = chars[i + 1]

        stoi[' '] = ' '

        encoded = lambda s: ''.join(stoi.get(ch, ch) for ch in s)

        for word in self.strs:
            list_of_encoding.append(encoded(word))

        return 'ع'.join(list_of_encoding) if strs else 'EMPTY'

    def decode(self, s: str):

        if s == 'EMPTY':
            return []

        if s == '':
            return ['']

        chars = list(string.ascii_letters)

        self.s = s
        
        itos = {}

        for i in range(len(chars) - 1):
            itos[chars[i]] = chars[i - 1]

        return [
            ''.join(itos.get(ch, ch) for ch in word)
            for word in s.split('ع')
        ]