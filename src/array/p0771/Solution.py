class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        jsum = 0
        for j in jewels:
            for s in stones:
                if j == s:
                    jsum += 1
        return jsum
        
if __name__ == '__main__':
    print('hello')
    jewels = "aA"
    stones = "aAAbbbb"
    solution = Solution()
    res = solution.numJewelsInStones(jewels, stones)
    print(res)

