class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count = defaultdict(list)
        for x in strs:
            abc = [0]*26
            for letter in range(len(x)):
                abc[ord(x[letter]) - ord('a')] += 1
            count[tuple(abc)].append(x)
        return list(count.values())