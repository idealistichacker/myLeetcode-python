"""
25. Reverse Nodes in k-Group
困难
相关标签
premium lock icon
相关企业
Given the head of a linked list, reverse the nodes of the list k at a time, and return the modified list.

k is a positive integer and is less than or equal to the length of the linked list. If the number of nodes is not a multiple of k then left-out nodes, in the end, should remain as it is.

You may not alter the values in the list's nodes, only nodes themselves may be changed.

 

Example 1:


Input: head = [1,2,3,4,5], k = 2
Output: [2,1,4,3,5]
Example 2:


Input: head = [1,2,3,4,5], k = 3
Output: [3,2,1,4,5]
 

Constraints:

The number of nodes in the list is n.
1 <= k <= n <= 5000
0 <= Node.val <= 1000
 

Follow-up: Can you solve the problem in O(1) extra memory space?
"""
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseKGroup(head: ListNode | None, k: int) -> ListNode | None:
        count = head
        length = 0
        while count is not None:
            count = count.next
            length += 1
        groups = length // k
        dummy = ListNode(-1, head)

        before = dummy
        start = before.next

        while  groups > 0:
            for _ in range(k-1):
                node = start.next
                start.next = node.next
                node.next = before.next
                before.next = node
            before = start
            start = start.next
            
            groups -= 1
        return dummy.next

            
ln = ListNode(1,ListNode(2, ListNode(3,ListNode(4,ListNode(5)))))
ln = reverseKGroup(ln, 2)
print(ln.next.next.next.next.val)