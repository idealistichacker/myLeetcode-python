# 424. Longest Repeating Character Replacement
# 中等
# 相关标签
# premium lock icon
# 相关企业
# You are given a string s and an integer k. You can choose any character of the string and change it to any other uppercase English character. You can perform this operation at most k times.

# Return the length of the longest substring containing the same letter you can get after performing the above operations.

 

# Example 1:

# Input: s = "ABAB", k = 2
# Output: 4
# Explanation: Replace the two 'A's with two 'B's or vice versa.
# Example 2:

# Input: s = "AABABBA", k = 1
# Output: 4
# Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA".
# The substring "BBBB" has the longest repeating letters, which is 4.
# There may exists other ways to achieve this answer too.
 

# Constraints:

# 1 <= s.length <= 105
# s consists of only uppercase English letters.
# 0 <= k <= s.length
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        cnt = {}
        left = 0
        max_len = 0

        for right, ch in enumerate(s):
            cnt[ch] = cnt.get(ch, 0) + 1

            # 👇 空 1：什么时候“少数派人数”超标了，需要把 left 往右挪？
            while (right - left + 1) - max(cnt.values()) > k:
                cnt[s[left]] -= 1
                left += 1

            # 👇 空 2：收缩完毕后窗口保证合法，怎么更新最大长度？
            max_len = max(max_len, right - left + 1)

        return max_len
