# 2105. Watering Plants II
# 中等
# 相关标签
# premium lock icon
# 相关企业
# 提示
# Alice and Bob want to water n plants in their garden. The plants are arranged in a row and are labeled from 0 to n - 1 from left to right where the ith plant is located at x = i.

# Each plant needs a specific amount of water. Alice and Bob have a watering can each, initially full. They water the plants in the following way:

# Alice waters the plants in order from left to right, starting from the 0th plant. Bob waters the plants in order from right to left, starting from the (n - 1)th plant. They begin watering the plants simultaneously.
# It takes the same amount of time to water each plant regardless of how much water it needs.
# Alice/Bob must water the plant if they have enough in their can to fully water it. Otherwise, they first refill their can (instantaneously) then water the plant.
# In case both Alice and Bob reach the same plant, the one with more water currently in his/her watering can should water this plant. If they have the same amount of water, then Alice should water this plant.
# Given a 0-indexed integer array plants of n integers, where plants[i] is the amount of water the ith plant needs, and two integers capacityA and capacityB representing the capacities of Alice's and Bob's watering cans respectively, return the number of times they have to refill to water all the plants.

 

# Example 1:

# Input: plants = [2,2,3,3], capacityA = 5, capacityB = 5
# Output: 1
# Explanation:
# - Initially, Alice and Bob have 5 units of water each in their watering cans.
# - Alice waters plant 0, Bob waters plant 3.
# - Alice and Bob now have 3 units and 2 units of water respectively.
# - Alice has enough water for plant 1, so she waters it. Bob does not have enough water for plant 2, so he refills his can then waters it.
# So, the total number of times they have to refill to water all the plants is 0 + 0 + 1 + 0 = 1.
# Example 2:

# Input: plants = [2,2,3,3], capacityA = 3, capacityB = 4
# Output: 2
# Explanation:
# - Initially, Alice and Bob have 3 units and 4 units of water in their watering cans respectively.
# - Alice waters plant 0, Bob waters plant 3.
# - Alice and Bob now have 1 unit of water each, and need to water plants 1 and 2 respectively.
# - Since neither of them have enough water for their current plants, they refill their cans and then water the plants.
# So, the total number of times they have to refill to water all the plants is 0 + 1 + 1 + 0 = 2.
# Example 3:

# Input: plants = [5], capacityA = 10, capacityB = 8
# Output: 0
# Explanation:
# - There is only one plant.
# - Alice's watering can has 10 units of water, whereas Bob's can has 8 units. Since Alice has more water in her can, she waters this plant.
# So, the total number of times they have to refill is 0.
 

# Constraints:

# n == plants.length
# 1 <= n <= 105
# 1 <= plants[i] <= 106
# max(plants[i]) <= capacityA, capacityB <= 109
from __future__ import annotations
# class Solution:
def minimumRefill(plants: List[int], capacityA: int, capacityB: int) -> int:
    times_A = 0
    times_B = 0
    left = 0
    right = len(plants) - 1
    restA = capacityA
    restB = capacityB
    conflict = len(plants)%2
    while left < right:
        restA = restA - plants[left]
        restB = restB - plants[right]
        if restA < 0:
            restA = capacityA - plants[left]
            times_A += 1
        if restB < 0:
            restB = capacityB - plants[right]
            times_B += 1
        left += 1
        right -= 1
    if conflict == 1:
        restA = restA - plants[left]
        restB = restB - plants[right]
        if restA >= restB:
            if restA < 0:
                times_A += 1
        else:
            if restB < 0:
                times_B += 1
    print(f"conflit is {conflict}")
    print(f"times_A is {times_A}")
    print(f"times_B is {times_B}")
    return times_A + times_B

plants = [1,2]
capacityA = 2
capacityB = 2
res = minimumRefill(plants, capacityA, capacityB)
print(res)


class Solution:
    def minimumRefill(self, plants: List[int], capacityA: int, capacityB: int) -> int:
        ans = 0
        a, b = capacityA, capacityB
        left, right = 0, len(plants) - 1

        while left < right:
            # Alice 浇水：不够就先灌满
            if a < plants[left]:
                ans += 1
                a = capacityA
            a -= plants[left]

            # Bob 浇水：不够就先灌满
            if b < plants[right]:
                ans += 1
                b = capacityB
            b -= plants[right]

            left += 1
            right -= 1

        # 奇数长度时，两人在中间相遇：只要水多的人都不够浇，就得加一次水
        if left == right and max(a, b) < plants[left]:
            ans += 1

        return ans