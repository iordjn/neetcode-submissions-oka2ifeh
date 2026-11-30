# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        current1 = list1

        current2 = list2

        main = None
        head = None

        if current1 is None and current2 is None:
            return None

        if main is None:
            if current1 is None:
                main = current2
                current2 = current2.next
                
            elif current2 is None:
                main = current1
                current1 = current1.next

            elif current1.val < current2.val:
                main = current1
                current1 = current1.next
            else:
                main = current2
                current2 = current2.next
            head = main
    
        while current1 is not None or current2 is not None:
            if current2 is None:
                main.next = current1
                main = current1
                current1 = current1.next
                continue

            if current1 is None:
                main.next = current2
                main = current2
                current2 = current2.next
                continue
            
            if current1.val > current2.val:
                main.next = current2
                main = current2
                current2 = current2.next
            else:
                main.next = current1
                main = current1
                current1 = current1.next

        return head
                

            
