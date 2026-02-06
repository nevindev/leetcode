from typing import Union, List

class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:        

        l: Union[int, None] = None
        r: Union[int, None] = None
        flower_dict = {}
        bloom_list = []

        for flower in flowers:
            if l is None or r is None:
                l = flower[0]
                r = flower[1]
            if flower[0] < l:
                l = flower[0]
            if flower[1] > r:
                r = flower[1]

        flower_dict = dict.fromkeys(range(l, r + 1), 0)

        for f in flowers:
            if f[0] == f[1]:
                flower_dict[f[0]] +=1
            else:
                for fi in range(f[0], f[1]+1):
                    flower_dict[fi] +=1
            
        for person in people:
            bloom_list.append(flower_dict.get(person, 0))
        
        return bloom_list