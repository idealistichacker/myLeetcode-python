"""
24. Swap Nodes in Pairs
中等
相关标签
premium lock icon
相关企业
Given a linked list, swap every two adjacent nodes and return its head. You must solve the problem without modifying the values in the list's nodes (i.e., only nodes themselves may be changed.)

 

Example 1:

Input: head = [1,2,3,4]

Output: [2,1,4,3]

Explanation:



Example 2:

Input: head = []

Output: []

Example 3:

Input: head = [1]

Output: [1]

Example 4:

Input: head = [1,2,3]

Output: [2,1,3]

 

Constraints:

The number of nodes in the list is in the range [0, 100].
0 <= Node.val <= 100
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head is None:
            return head
        dummy = ListNode(-1, head)
        before = dummy
        start = head
        while start.next is not None:
            node = start.next
            start.next = node.next
            node.next = before.next
            before.next = node

            before = start
            start = start.next
            if start is None:
                return dummy.next
        return dummy.next

ls = ListNode(1,ListNode(2,ListNode(3,ListNode(4))))
swapPairs(ls)
print(ls.val)