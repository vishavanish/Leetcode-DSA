class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq= {}
        for el in nums:
            freq[el] =  freq.get(el ,0) + 1

        # print(freq)

        ans = max(freq, key= freq.get)
        return ans

                
                