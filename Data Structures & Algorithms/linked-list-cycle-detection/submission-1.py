# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = []

        while head:
            curr = head.next
            head = curr
            if head in seen:
                print(seen)
                return True
            seen.append(head)
        return False