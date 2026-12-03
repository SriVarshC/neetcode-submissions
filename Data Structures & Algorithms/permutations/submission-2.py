class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []
        used = set()

        def explore():
            if len(nums) == len(path):
                result.append(path.copy())
                return

            for num in nums:
                if num in used:
                    continue
                
                path.append(num)
                used.add(num)
                explore()
                path.pop()
                used.remove(num)

        explore()
        return result
        

        