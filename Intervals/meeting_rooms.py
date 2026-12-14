# Meeting Rooms (LeetCode 252 / NeetCode) - Easy
#
# Approach: sort the meetings by start time. Then any clash must be between
# two neighbours: if the previous meeting ends after the next one starts
# (i1.end > i2.start), one person can't attend both -> return False.
# A meeting ending exactly when the next starts (end == start) is fine.
#
# Time:  O(n log n) - the sort
# Space: O(1) extra (O(n) for Python's sort)

from typing import List


# Definition of Interval (as given by NeetCode / LintCode):
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end


class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key= lambda i:i.start)
        for i in range(1,len(intervals)):
            i1 = intervals[i-1]
            i2 = intervals[i]
            if i1.end > i2.start:
                return False
        return True
