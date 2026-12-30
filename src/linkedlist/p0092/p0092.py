"""
92. Reverse Linked List II
中等
相关标签
premium lock icon
相关企业
Given the head of a singly linked list and two integers left and right where left <= right, reverse the nodes of the list from position left to position right, and return the reversed list.

 

Example 1:


Input: head = [1,2,3,4,5], left = 2, right = 4
Output: [1,4,3,2,5]
Example 2:

Input: head = [5], left = 1, right = 1
Output: [5]
 

Constraints:

The number of nodes in the list is n.
1 <= n <= 500
-500 <= Node.val <= 500
1 <= left <= right <= n
 

Follow up: Could you do it in one pass?
"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
# Input: head = [1,2,3,4,5], left = 2, right = 4
# Output: [1,4,3,2,5]
#In:[5]
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        """
        #逐个反转法:
        #用虚拟头节点避免麻烦的边界情况讨论
        dummy = ListNode(0, head)

        #1.找到并记录反转区间的前一个节点：
        before = dummy
        for _ in range(left - 1):
            before = before.next

        #2.记录开始反转区间的一个节点:
        start = before.next

        #3.反转区间[left, right]
        prev = None
        current = start

        for _ in range(right - left + 1):
            nextNode = current.next
            current.next = prev
            prev = current
            current = nextNode

        before.next = prev
        start.next = current

        return dummy.next
        """

        #头插法反转:
        #找到反转区间的前一个节点，依次把反转区间的头节点h的后一个节点插到反转区间的前一个节点后直到h变成反转区间的最后一个节点
        #1.找到反转区间前的节点
        dummy = ListNode(0, head)
        before = dummy
        for _ in range(left-1):
            before = before.next
        #2.反转区间,先反转中间的
        start = before.next
        for _ in range(right - left):
            node = start.next
            start.next = node.next
            node.next = before.next
            before.next = node
        return dummy.next







ln = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
# print(ln.next.val)
# reverseBetween(ln, 2, 4)
# print(ln.next.next.val)
ln2 = ListNode(5)
reverseBetween(ln2, 1, 1)
print(ln2.val)