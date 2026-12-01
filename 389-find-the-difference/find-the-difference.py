class Solution:
    def findTheDifference(self, s: str, t: str) -> str:

        frequency = {}

        for ch in s:
            frequency[ch] = frequency.get(ch, 0) + 1

        for ch in t:
            frequency[ch] = frequency.get(ch, 0) - 1

        for ch in frequency:
            if frequency[ch] == -1:
                return ch
            