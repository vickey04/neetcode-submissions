class Solution:

    def encode(self, strs: List[str]) -> str:
        delimiter = "#"
        encoded_output = ""
        for word in strs:
            encoded_output += str(len(word)) + "#" + word
        return encoded_output

    def decode(self, s: str) -> List[str]:
        strs = []
        print(f'decode input: {s}')
        lenStr = ""
        index = 0
        while index < len(s):
            if s[index] == "#":
                length = int(lenStr)
                print(f'index: {index + 1} length: {index + 1 + length} res: {s[2:6]}')
                word = s[index + 1:index + 1 + length]
                strs.append(word)
                lenStr = ""
                index = index + 1 + length
            else:
                lenStr = lenStr + s[index]
                index = index + 1
        return strs