# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def listnode_to_list(self, linkednode: Optional[ListNode]) -> list[int]:
        curr = linkednode
        result = []

        while curr:
            result.append(curr.val)
            temp = curr.next
            curr = temp

        return result
    
    def list_to_listnode(self, l: list[int]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        for x in l:
            curr.next = ListNode(x)
            curr = curr.next
        return dummy.next

    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        list1 = self.listnode_to_list(list1)
        list2 = self.listnode_to_list(list2)
        return self.list_to_listnode(sorted(list1 + list2))
