# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        before = dummy

        while True:
            last = before
            for i in range(k):
                last = last.next
                if not last:
                    return dummy.next

            first = before.next
            after = last.next

            prev = after
            curr = first
            while curr != after:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp

            before.next = last

            before = first
        