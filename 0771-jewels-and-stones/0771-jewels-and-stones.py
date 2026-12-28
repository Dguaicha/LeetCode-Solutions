class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        j = set()
        for x in jewels:
            j.add(x)

        counter = 0
        for x in j:
            counter += stones.count(x)

        return counter