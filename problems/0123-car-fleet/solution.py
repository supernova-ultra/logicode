class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)        # closest to target first
        fleets = 0
        lead_d, lead_s = 0, 1                                    # lead time as a fraction d / s
        for p, s in cars:
            d = target - p
            if fleets == 0 or d * lead_s > lead_d * s:           # slower than the fleet ahead
                fleets += 1
                lead_d, lead_s = d, s
        return fleets
