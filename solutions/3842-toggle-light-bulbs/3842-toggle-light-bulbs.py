class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        currently_on = set()
        for bulb in bulbs:
            if bulb in currently_on:
                currently_on.remove(bulb)
            else:
                currently_on.add(bulb)
        return sorted(list(currently_on))