class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort()
        index = 0
        size = len(intervals)
        answer = 0
        while index < size:
            start = intervals[index][0]
            end = intervals[index][1]
            i = index + 1
            while i < size:
                if intervals[i][0] < end:
                    answer += 1
                    if intervals[i][1] < end:
                        break
                    i += 1
                else:
                    break
            index = i
        return answer