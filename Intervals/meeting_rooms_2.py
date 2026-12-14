# Meeting Rooms II (LeetCode 253 / NeetCode) - Medium
#
# Approach: built from Meeting Rooms I. Sort by start time (same as I), but
# instead of comparing with the PREVIOUS meeting, compare with the room that
# frees up EARLIEST. Keep a min heap of end times, one per room in use.
# For each meeting: if the earliest end <= this start, that room is free, so
# pop it (reuse the room); then push this meeting's end. The heap only holds
# rooms in use, so len(rooms) at the end = the most rooms needed at once.
# Why "count overlaps with the previous meeting" fails: [1,5],[2,6],[5,8]
# overlaps twice in a row (says 3 rooms) but [1,5] frees its room at 5,
# so the answer is 2.
#
# Time:  O(n log n) - sort + one heap push/pop per meeting
# Space: O(n) - the heap

import heapq
from typing import List


# Definition of Interval (as given by NeetCode / LintCode):
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end


class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # What if you have meeting rooms logic but instead of when it overlap, you increment count?
        intervals.sort(key= lambda i:i.start)     # same as Meeting Rooms I
        rooms = []                                 # min heap of end times, one per room in use

        for meeting in intervals:
            if rooms and rooms[0] <= meeting.start:    # earliest room is free by now
                heapq.heappop(rooms)                   # reuse that room
            heapq.heappush(rooms, meeting.end)         # this meeting now holds a room
        
        return len(rooms)
