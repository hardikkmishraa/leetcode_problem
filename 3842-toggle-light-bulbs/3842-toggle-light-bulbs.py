class Solution(object):
    def toggleLightBulbs(self, bulbs):
        d={}
        for i in bulbs:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        a=[]
        for key,items in d.items():
            if items%2!=0:
                a.append(key)
        a.sort()
        return a