class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        # # brute force solution using nested loop
        # for i in range(len(arr)):
        #     count = 0
        #     for j in range(len(arr)):
        #         if arr[i] == arr[j]:
        #             count += 1
        #     if count == 1:
        #         k -= 1
        #         if k == 0:
        #             return arr[i]

        # return ""
        
         # optimised solution using dictionary
        freq = {}
        for word in arr:
            freq[word] = freq.get(word, 0) + 1  # - If the word doesn't exist, it returns 0. +1 increases its frequency. The updated value is stored in the dictionary.
        for word in arr:
            if freq[word] == 1:
                k -= 1
                if k == 0:
                    return word

        return ""