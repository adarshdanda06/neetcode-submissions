# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        stack = []

        node = head
        while node:
            while stack and node.val > stack[-1].val:
                stack.pop()

            stack.append(ListNode(node.val))
            node = node.next
        print("test")
        for i in range(len(stack) - 2, -1, -1):
            stack[i].next = stack[i + 1]

        print(stack)
        return stack[0]
