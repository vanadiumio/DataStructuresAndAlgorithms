class UnionFind{
    private int[] root;
    private int[] rank;
    public UnionFind(int size){
        for(int i=0;i<size;i++){
            root[i]=i;
            rank[i]=1;
        }
    }

    public int find(int x){
        while(x!=root[x]){
            x=root[x];
        }
        return x;
    }

    public void union(int x,int y){
        int rootX=find(x);
        int rootY=find(y);
        if(rootX!=rootY){
            if(rank[rootX]>rank[rootY]){
                rank[rootY]=rootX
            }else if(rank[rootY]>rank[rootX]){
                rank[rootX]=rootY;
            }else{
                rank[rootY]==rootX;
                rank+=1;
            }
        }
    }

    public boolean isConnected(int x,int y){
        return find(x)==find(y);
    }

}