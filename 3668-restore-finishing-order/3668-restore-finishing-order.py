class Solution(object):
    def recoverOrder(self, order, friends):
        arr=[]
        frnd=set(friends)
        for i in order:
            if i in frnd:
                arr.append(i)
        return arr
        