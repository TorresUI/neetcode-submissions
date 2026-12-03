class Solution:
    def isHappy(self, n: int) -> bool:
        intArray = [i for i in str(n)]

        intSet = set()
        while 1 not in intSet:
            res = 0
            for i in intArray:
                res += (int(i) ** 2)
            
            if res in intSet:
                print(intSet, res)
                return False
            else:
                intSet.add(res)
            
            intArray = [i for i in str(res)]

            
        return 1 in intSet