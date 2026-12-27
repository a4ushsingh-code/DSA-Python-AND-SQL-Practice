class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        #Brute force
        # ans= []
        # for i in range (len(nums)):
        #     count = 0
        #     for j in range (len(nums)):
        #         if nums[i]>nums[j]:
        #             count+=1
        #     ans.append(count)

        # return ans

        #Optimal using hashing and prefixsum
        ans= []
        hash_arr= [0]*101
        for i  in nums:
            hash_arr[i] += 1
        for i in range(1,101):
            hash_arr[i] = hash_arr[i]+hash_arr[i-1] #Prefix sum
        for i in nums:
            if i == 0:
                ans.append(0)
            else:
                ans.append(hash_arr[i-1])
        return ans
        