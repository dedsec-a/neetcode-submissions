from typing import List


class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        cand1 = cand2 = None
        count1 = count2 = 0

        # Pass 1: Boyer-Moore candidate selection
        for n in nums:
            if cand1 == n:
                count1 += 1
            elif cand2 == n:
                count2 += 1
            elif count1 == 0:
                cand1, count1 = n, 1
            elif count2 == 0:
                cand2, count2 = n, 1
            else:
                count1 -= 1
                count2 -= 1

        # Pass 2: Verify actual frequencies (> n // 3)
        count1 = count2 = 0
        for n in nums:
            if n == cand1:
                count1 += 1
            elif n == cand2:
                count2 += 1

        threshold = len(nums) // 3
        res = []
        if count1 > threshold:
            res.append(cand1)
        if count2 > threshold and cand2 != cand1:
            res.append(cand2)

        return res