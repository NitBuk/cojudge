import heapq


class Solution:
    def mergeKLists(self, lists):
        # ListNode is not directly comparable when vals tie; include a counter.
        heap = []
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))
        dummy = ListNode(0)  # noqa: F821
        tail = dummy
        counter = len(lists)
        while heap:
            val, _, node = heapq.heappop(heap)
            tail.next = node
            tail = node
            if node.next:
                heapq.heappush(heap, (node.next.val, counter, node.next))
                counter += 1
        tail.next = None
        return dummy.next
