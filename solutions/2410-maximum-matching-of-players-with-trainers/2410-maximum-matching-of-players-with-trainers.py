class Solution:
    def matchPlayersAndTrainers(self, players: list[int], trainers: list[int]) -> int:
        players.sort()
        trainers.sort()
        player_index = 0
        trainer_index = 0
        answer = 0
        while player_index < len(players) and trainer_index < len(trainers):
            if players[player_index] <= trainers[trainer_index]:
                answer += 1
                player_index += 1
            trainer_index += 1
        return answer