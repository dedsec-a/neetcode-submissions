class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        left = 0
        right = len(s) - 1
        while left < right:
            self.swap(s, left, right)
            left += 1
            right -= 1

    def swap(self, s: list[str], left: int, right: int) -> None:
        s[left], s[right] = s[right], s[left]