# Fifteen Puzzle Solver (A*)
import heapq,random
GOAL=tuple(range(1,16))+(0,)
def manhattan(state):
    total=0
    for i,v in enumerate(state):
        if v:total+=abs(i//4-(v-1)//4)+abs(i%4-(v-1)%4)
    return total
def neighbours(state):
    i=state.index(0);r,c=i//4,i%4;out=[]
    for dr,dc,label in [(-1,0,"Up"),(1,0,"Down"),(0,-1,"Left"),(0,1,"Right")]:
        nr,nc=r+dr,c+dc
        if 0<=nr<4 and 0<=nc<4:
            j=nr*4+nc;lst=list(state);lst[i],lst[j]=lst[j],lst[i]
            out.append((tuple(lst),label))
    return out
def solvable(state):
    tiles=[v for v in state if v];inv=sum(1 for i in range(len(tiles)) for j in range(i+1,len(tiles)) if tiles[i]>tiles[j])
    blank_row_from_bottom=4-(state.index(0)//4)
    return (inv+blank_row_from_bottom)%2==1
def solve(start):
    heap=[(manhattan(start),0,start,[])];seen={start:0}
    while heap:
        f,g,state,path=heapq.heappop(heap)
        if state==GOAL:return path
        for nxt,label in neighbours(state):
            if seen.get(nxt,10**9)>g+1:
                seen[nxt]=g+1;heapq.heappush(heap,(g+1+manhattan(nxt),g+1,nxt,path+[label]))
    return None
def scramble(moves=12,seed=4):
    rng=random.Random(seed);state=GOAL;prev=None
    for _ in range(moves):
        options=[s for s,_ in neighbours(state) if s!=prev]
        prev,state=state,rng.choice(options)
    return state
def show(state):
    return "\n".join(" ".join(f"{state[r*4+c]:2d}" if state[r*4+c] else " ." for c in range(4)) for r in range(4))
if __name__=="__main__":
    start=scramble(14,seed=8);print(show(start))
    print("Solvable:",solvable(start),"Manhattan:",manhattan(start))
    path=solve(start);print(f"Optimal solution ({len(path)} moves):"," ".join(path))
