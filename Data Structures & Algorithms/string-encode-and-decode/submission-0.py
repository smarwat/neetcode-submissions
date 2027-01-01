class Solution:

    def encode(self, strs: List[str]) -> str:
            string = []
            for word in strs:
                string.append(f"{len(word)}#{word}")
            return "".join(string)
    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            word = []
            length = []
            while s[i] != '#':
                length.append(s[i])
                i += 1
            j = int("".join(length))
            i += 1
            for l in range(j):
                word.append(s[i])
                i += 1
            result.append("".join(word))       

        return result