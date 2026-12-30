class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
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