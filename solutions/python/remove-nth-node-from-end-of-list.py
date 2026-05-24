class Solution:
    def removeNthFromEnd(self, head, n: int):
        dummy = ListNode(0, head)  # noqa: F821
        fast = slow = dummy
        for _ in range(n):
            fast = fast.next
        while fast.next:
            fast = fast.next
            slow = slow.next
        slow.next = slow.next.next
        return dummy.next
