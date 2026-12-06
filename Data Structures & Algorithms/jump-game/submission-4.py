class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # start from end and see if any nums can reach last index
        # last index item name doesnt matter
        # so lets say if at last inde
        # We will keep going backwards until we find a num taht can make a jump there
        # So track hump?

        # if len(nums) == 2:
        #     if nums[0] >= 1:
        #         return True
        #     else:
        #         return False

        k = len(nums) - 1


        jump_to = k
        while k >= 0:

            if nums[k] >= (jump_to-k):
                jump_to = k

            k -=1


        if jump_to == 0:
            return True

        return False





        