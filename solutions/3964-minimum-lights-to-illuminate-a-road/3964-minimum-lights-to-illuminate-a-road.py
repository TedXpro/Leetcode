class Solution:
    def minLights(self, lights: list[int]) -> int:
        light_coverage = []
        size = len(lights)
        for i in range(size):
            if lights[i] > 0:
                start = max(0, i - lights[i])
                end = min(size - 1, i + lights[i])
                light_coverage.append([start, end])
        light_coverage.sort()
        overlapping_lights = []
        index = 0
        while index < len(light_coverage):
            start = light_coverage[index][0]
            end = light_coverage[index][1]
            curr_index = index + 1
            while curr_index < len(light_coverage):
                curr_start = light_coverage[curr_index][0]
                if curr_start <= end:
                    end = max(end, light_coverage[curr_index][1])
                    curr_index += 1
                else:
                    break
            overlapping_lights.append([start, end])
            index = curr_index

        answer = 0
        next_box = 0
        for start, end in overlapping_lights:
            gap = start - next_box
            answer += (gap + 2) // 3
            next_box = end + 1
        
        gap = size - next_box
        answer += (gap + 2) // 3
        return answer

