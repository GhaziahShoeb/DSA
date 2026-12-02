class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        res = []
        for i in range(m):
            res.append(nums1[i])
        for j in range(n):
            res.append(nums2[j])
        res.sort()
        nums1[:] = res

        
        