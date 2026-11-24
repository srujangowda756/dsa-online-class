class Solution:
    def isPalindrome(self, s: str) -> bool:
        low=0
        high=len(s)-1

        while low<high:
            if not s[low].isalnum():
                low+=1
                continue

            if not s[high].isalnum():
                high-=1
                continue
            if s[low].lower()!=s[high].lower():
                return False

            low+=1
            high-=1

        return True


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left=0
        for i in range(len(nums)):
            if nums[i]!=0:
                nums[left],nums[i]=nums[i],nums[left]
                left+=1
        
        