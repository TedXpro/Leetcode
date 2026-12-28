class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagram_dict = {}

        for curr_str in strs:
            sorted_str = "".join(sorted(curr_str))
            anagram_dict.setdefault(sorted_str, []).append(curr_str)
        
        answer = []
        for val in anagram_dict.values():
            answer.append(val)
        
        return answer