class Solution(object):
    def minimumCost(self, nums, k, dist):
        """
        :type nums: List[int]
        :type k: int
        :type dist: int
        :rtype: int
        """
        from sortedcontainers import SortedList
        k -= 1  
        current_sum = sum(nums[:dist + 2])
        left_set = SortedList(nums[1:dist + 2])
        right_set = SortedList()
        while len(left_set) > k:
            x = left_set.pop()
            current_sum -= x
            right_set.add(x)

        min_cost = current_sum
        for i in range(dist + 2, len(nums)):
            outgoing = nums[i - dist - 1]
            if outgoing in left_set:
                left_set.remove(outgoing)
                current_sum -= outgoing
            else:
                right_set.remove(outgoing)
            incoming = nums[i]
            if left_set and incoming < left_set[-1]:
                left_set.add(incoming)
                current_sum += incoming
            else:
                right_set.add(incoming)
            while len(left_set) < k:
                x = right_set.pop(0)
                left_set.add(x)
                current_sum += x

            while len(left_set) > k:
                x = left_set.pop()
                current_sum -= x
                right_set.add(x)

            min_cost = min(min_cost, current_sum)
        return min_cost
