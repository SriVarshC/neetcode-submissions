class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []

        def explore():
            if len(nums) == len(path):
                result.append(path.copy())
                return

            for num in nums:
                if num in path:
                    continue
                
                path.append(num)
                explore()
                path.pop()

        explore()
        return result
        

        