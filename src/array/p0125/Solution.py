# 125. Valid Palindrome
# 简单
# 相关标签
# premium lock icon
# 相关企业
# A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

# Given a string s, return true if it is a palindrome, or false otherwise.

 

# Example 1:

# Input: s = "A man, a plan, a canal: Panama"
# Output: true
# Explanation: "amanaplanacanalpanama" is a palindrome.
# Example 2:

# Input: s = "race a car"
# Output: false
# Explanation: "raceacar" is not a palindrome.
# Example 3:

# Input: s = " "
# Output: true
# Explanation: s is an empty string "" after removing non-alphanumeric characters.
# Since an empty string reads the same forward and backward, it is a palindrome.
 

# Constraints:

# 1 <= s.length <= 2 * 105
# s consists only of printable ASCII characters.

# class Solution:
def isPalindrome(s: str) -> bool:
    s_lower = s.lower()
    print(s_lower)
    left = 0
    right = len(s_lower) - 1
    #当字符只剩一个时不需要和自己比较，故为<而不是<=
    while left < right:
        # print(f"Debug: left is {left}")
        # print(f"Debug: right is {right}")
        # print(not s_lower[left].isalnum)
        # print(f"Debug: {s_lower[left]}")
        while not s_lower[left].isalnum() and left < right:
            # print(f"Debug: {s_lower[left]}")
            left += 1
        while not s_lower[right].isalnum() and left < right:
            # print(f"Debug: {s_lower[right]}")
            right -= 1
        if s_lower[left] != s_lower[right]:
            return False
        left += 1
        right -= 1
    return True

s = "  "
print(isPalindrome(s))