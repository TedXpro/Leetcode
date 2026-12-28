class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        answer = []
        intervals.sort()
        index = 0
        size = len(intervals)
        while index < size:
            start = intervals[index][0]
            end = intervals[index][1]
            i = index
            while i < size:
                if intervals[i][0] <= end:
                    end = max(end, intervals[i][1])
                    i += 1
                else:
                    break
            index = i
            answer.append([start, end])
        return answer