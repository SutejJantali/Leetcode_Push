class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        m = presses
        if m == 0:
            return 1

        if m == 1:
            if n == 1:
                return 2
            if n == 2:
                return 3
            
            return 4

        if m == 2:
            if n == 1:
                return 2
            if n == 2:
                return 4

            return 7  

        if n == 1:
            return 2
        if n == 2:
            return 4

        return 8