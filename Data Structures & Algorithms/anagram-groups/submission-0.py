class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # create dictionary - key: letters, val: index
        anagram_groups = {}

        for i, string in enumerate(strs):
            # build key
            key = tuple(sorted(string))

            if key in anagram_groups:
                anagram_groups[key].append(i)
                continue
            anagram_groups[key] = [i]
        
        # recontruct result
        res = []

        for group in anagram_groups.values():
            anagram_group = [strs[i] for i in group]
            res.append(anagram_group)
        
        return res