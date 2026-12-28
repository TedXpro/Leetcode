class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort()
        start = 0
        size = len(people)
        end = size - 1
        num_of_boats = 0
        while start <= end:
            if people[start] + people[end] <= limit:
                start += 1
            num_of_boats += 1
            end -= 1

        return num_of_boats