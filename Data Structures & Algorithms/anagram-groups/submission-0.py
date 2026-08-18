class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:


        anagram = [0] * 26
        anagramList = {}

        for word in strs:
            anagram = [0] * 26
            for letter in word:
                anagram[ord(letter) - ord('a')] += 1
            anagramKey = tuple(anagram)
            if anagramKey not in anagramList: anagramList[anagramKey] = []
            anagramList[anagramKey].append(word)
            # print(anagramList.get(anagramKey))
        # print(anagramList.values())
        return list(anagramList.values())

        