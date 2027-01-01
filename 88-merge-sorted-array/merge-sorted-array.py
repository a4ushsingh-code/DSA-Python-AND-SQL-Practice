class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        #brute force
        temp = []
        for i in range(m):
            temp.append(nums1[i])
        for j in range(n):
            temp.append(nums2[j])
        temp.sort()
        for i in range(m+n):
            nums1[i]=temp[i]
        return nums1

        