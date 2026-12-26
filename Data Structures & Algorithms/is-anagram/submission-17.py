class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_map, t_map = dict(), dict()

        for i in range(len(s)):
            s_letter, t_letter = s[i], t[i]

            s_map[s_letter] = s_map.get(s_letter, 0) + 1
            t_map[t_letter] = t_map.get(t_letter, 0) + 1

        return True if s_map == t_map else False