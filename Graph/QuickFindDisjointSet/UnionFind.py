class UnionFind:
    def __init__(self,size):
        for i in range(0,size):
            self.root[i]=i

    def find(self,x):
        return self.root[x]

    def union(self,x,y):
        rootX=self.find(x)
        rootY=self.find(y)
        if rootX!=rootY:
            for i in range(0,len(self.root)):
                if self.root[i]==rootY:
                    rootX=self.root[i]

    def isConnected(self,x,y):
        return self.find(x)==self.find(y)


    
