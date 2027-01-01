class Solution(object):
    def sortPeople(self, names, heights):
        dic = {}
        for name, height in zip(names, heights):
            dic[height] = name
            
        res = []
        for height in sorted(dic.keys(), reverse=True):
            res.append(dic[height])
            
        return res
