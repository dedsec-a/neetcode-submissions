class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        my_map = {}
        for ch in s:
            my_map[ch] = my_map.get(ch, 0) + 1

        for ch in t:
            count = my_map.get(ch, 0)
            if count == 0:
                return False
            my_map[ch] = count - 1

        return True