

class Solution:

    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # So we want to loop through the list observing the numbers and
        # their index. From there we can work out what the corresponding
        # number should be and check whether that is in the list. If we
        # happen to find it then we can look up the index of this second
        # number and return both indexes. We do of course have to double
        # check that the indexes are not the same first.
        #
        # N.B. This solution assumes there are no repeat numbers

        for idx_1, number_1 in enumerate(nums):  # Loop the list
            number_2 = target - number_1  # Calculate second number (required number)  # noqa: E501
            if number_2 in nums:  # Check second is in
                idx_2 = nums.index(number_2)  # Find index
                if idx_1 != idx_2:  # Check unique
                    return [idx_1, idx_2]  # Return indexes

        # Raise an exception if no solution can be found
        raise Exception("No solution found!")
