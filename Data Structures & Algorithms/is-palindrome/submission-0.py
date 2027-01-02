class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = []
        s = s.lower()
        for ch in s:
            if ch.isalnum():
                word.append(ch)
        word = "".join(word)
        for i, ch in enumerate(word):
            if word[i] != word[-i -1]:
                return False
        return True