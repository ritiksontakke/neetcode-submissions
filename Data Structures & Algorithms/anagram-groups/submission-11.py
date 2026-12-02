class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}

        for str1 in strs:
            key = "".join(sorted(str1))

            if key not in group:
                group[key] = []
            group[key].append(str1)
        return list(group.values())

