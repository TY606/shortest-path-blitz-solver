import os,heapq
def main():
    f=os.listdir('/input')[0]
    nums=list(map(int,open('/input/'+f,'rb').read().split()))
    n,m,q=nums[:3]; adj=[[] for _ in range(n)]; p=3
    for _ in range(m):
        u,v,w=nums[p:p+3]; p+=3; adj[u].append((v,w))
    queries=[(nums[p+2*i],nums[p+2*i+1]) for i in range(q)]
    by={}
    for i,(s,t) in enumerate(queries): by.setdefault(s,[]).append((t,i))
    ans=[-1]*q; INF=10**30
    for s,qs in by.items():
        dist=[INF]*n; dist[s]=0; h=[(0,s)]; need={t for t,_ in qs}; found=0
        while h and found<len(need):
            d,u=heapq.heappop(h)
            if d!=dist[u]: continue
            if u in need: found+=1
            for v,w in adj[u]:
                nd=d+w
                if nd<dist[v]: dist[v]=nd; heapq.heappush(h,(nd,v))
        for t,i in qs: ans[i]=dist[t] if dist[t]<INF else -1
    os.makedirs('/output',exist_ok=True)
    open('/output/'+f[:-3]+'.out','w').write('\n'.join(map(str,ans))+'\n')
main()
