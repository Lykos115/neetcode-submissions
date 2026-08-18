class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        sArr = [0] * 26
        tArr = [0] * 26

        for letter in s:
            sArr[ord('a') - ord(letter)] += 1

        for letter in t:
            tArr[ord('a') - ord(letter)] += 1
        return sArr == tArr