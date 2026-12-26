class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        bulb_states = [0] * 101
        
        for index in bulbs:
            bulb_states[index] ^= 1
        return [index for index, state in enumerate(bulb_states) if state]
