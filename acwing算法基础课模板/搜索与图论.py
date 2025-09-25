#dfs 
"""给定一个数n,输出从1-n 的全排列"""
def dfs(n,path,used,res):
    if len(path) == n:    #当前路径的出口
        res.append(path[:]) 
        return 
        
    for i in range(1,n+1):
        if used[i]:
            continue  #找到下一个可用的数
        used[i] =True #找到之后打上标记
        path.append(i)  #将其加入路径
        dfs(n,path,used,res)  #递归到下一层
        path.pop() #回溯
        used[i] = False #取消标记
    return res

n = int(input())
path = []
used = [False]*(n+1)  #因为全排列中的数字从1开始，大小设置为 n+1 就不用再有偏移量
res = []
dfs(n,path,used,res)
for i in res:
    print(i)




"""给定一个数组,数组中可能会包含重复元素,生成不重复的全排列
输入[1,1,2]
输出： 1 1 2
       1 2 1
       2 1 1
去重的关键思路： 元素相同的情况下，只有前一个元素被使用了，后一个元素才能被使用，否则跳过
"""

def dfs(nums,path,used,res):
    if len(path) == len(nums):
        res.append(path[:])
        return 
    for i in range(len(nums)):
        if used[i] :
            continue 
        if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
            continue  
        path.append(nums[i])
        used[i] = True 
        dfs(nums,path,used,res)
        path.pop()
        used[i] = False 
    return res

nums = [1,1,2]
path = []
used = [False]*len(nums)
res = []
nums.sort()  #排序才能让相同的元素相邻
dfs(nums,path,used,res)



"""n 皇后问题
在国际象棋的棋盘上,将n个皇后放到n*n 的棋盘上,使得皇后之间不能互相攻击，即不能在同一行，
同一列,同一斜线上
给定整数n 返回所有不同的n皇后问题的解决方案


"""


def solve_n_q(n):
    def dfs(row,cols,dg,udg,board,res):
        n = len(board)
        if row == n:
            res.append(["".join(row) for row in board])
            return 
        
        #在当前行中，递归所有的列
        for col in range(n):
            if col in cols or (row-col) in dg or (row+col) in udg :
                continue 
            board[row][col] = "Q"
            cols.add(col)
            dg.add(row-col)
            udg.add(row+col)
            dfs(row+1,cols,dg,udg,board,res)
            #回溯，撤销选择
            board[row][col] ="."  
            cols.remove(col)
            dg.remove(row-col)
            udg.remove(row+col)

    board = [["."]*n for _ in range(n)]
    res = []
    dfs(0,set(),set(),set(),board,res)
    return res 


n = int(input())
res = solve_n_q(n)
for i in res:
    print(i)    
    

    
#Bfs 
"""走迷宫问题
给定一个n*m 的二维整数数组,用来表示一个迷宫，数组中只包含0,1, 0表示可以走的路
1 表示墙壁，
最初,人站在(1,1)的位置每次可以向上向下，左右任意方向移动一次，如果要移动到右下角的（n.m），
至少移动几次？

"""
from collections import deque
def bfs_maze(maze):
    n = len(maze)  #N行
    m = len(maze[0]) #M列
    dx =[-1,1,0,0]
    dy = [0,0,-1,1]
    directions = [(-1,0),(1,0),(0,1),(0,-1)] #四个移动方向，左右上下
    
    queue = deque([(0,0,0)])   #(x,y,step)

    prev = {} #记录路径回溯点

    
    while queue:
        
        x,y,step= queue.popleft()
        
        
        #如果到达终点
        if (x,y)== (n-1,m-1):
            path = [] #记录路径
            while (x,y) in prev:
                path.append((x,y))   #将当前点加入路径
                x,y = prev[(x,y)]  #回溯到上一个点
            
            path.append((0,0)) #将起点记录到路径中
            path.reverse()  #路径反转
            
            for i in path:
                print(i)
            print(step)
            return 
        #遍历四个方向，找到可以移动的坐标，打上标记，加入队列
        
        
        for dx,dy in directions:
            nx,ny = x+dx,y+dy
            if 0 <=nx< n and 0<=ny<m and maze[nx][ny] == 0 and (nx,ny) not in prev :
                queue.append((nx,ny,step+1))

                prev[(nx,ny)] = (x,y) 
    print(-1)

n, m = map(int, input("输入行数和列数: ").split())
maze = [list(map(int, input().split())) for _ in range(n)]
bfs_maze(maze)




#图的存储 ：邻接表
"""链式向前向星存储图 用数组来代替链表"""
n = 100010
e = [0]*n
ne = [-1]*n
h = [-1]*n
idx = 0
st =[False]*n
#在a,b 之间添加一条边
def add(a,b):
    #单向图
    global idx
    e.append(b)
    ne.append(h[a])
    h[a] = idx
    idx+=1
    
    #双向图
    """
    e.append(a)
    ne.append(h[b])
    h[b] = idx
    idx+=1
    或者用 add(b,a) 来表示
    
    """
    
    
#树和图的遍历
#深度优先搜索
def dfs(u):
    st[u] = True 
    print(u)
    i = h[u] 
    while i != -1:
        j = e[i]
        if not st[j]:
            dfs(j)
        i = ne[i]
    
#广度优先搜索
def bfs(start):
    queue = deque([start])
    st[start] = True 
    
    while queue:
        u  =  queue.popleft()
        print(u)
        
        i = h[u]
        while i != -1:
            j = e[i]
            if not st[j]:
                queue.append(j)
                st[j]  = True
            i = ne[i]

#树的重心
"""给定一颗树,树中包含n个结点,编号(1-n)
和n-1 条无向边，找到树的中心点，并输出将中心删除，如果将这个点删除后，
剩余各个连通块中点数的最大值偏小，那么这个结点被称之为树的重心
第一行包含整数n代表树的节点数
接下来的n-1 行,每行包含两个整数a,b 表示a,b 之间有一条边
输出一个整数m,表示重心
"""
#初始化
n = int(input())
e = []
ne = []
h = [-1]*(n+1)
idx = 0
st = [False]*(n+1) 
#设置全局变量
best_part = n #初始化最优子树的大小
centroid = -1 #存储重心节点

#存储，添加边
def add(a,b):
    global idx 
    e.append(b)
    ne.append(h[a])
    h[a] = idx
    idx +=1
    
    e.append(a)
    ne.append(h[b])
    h[b] =idx
    idx+=1

#以u这个数为根的子树的大小
def dfs_root(u):
    st[u] = True
    sumn = 1  #当前树大小
    max_part = 0 #记录以u为根的子树中，最大子树的大小
    
    i = h[u]
    while i != -1 :
        j = e[i]
        if not st[j]:
            s = dfs_root(j)  #子树的大小
            max_part = max(max_part,s)  
            sumn +=s
        i = ne[i]
    max_part = max(max_part,n-sumn)  #计算删除u 之后的最大的连通块
        
    global best_part,centroid
    if max_part < best_part:
        best_part = max_part
        centroid = u
        

    return sumn   #保证递归返回的是子树的大小

for _ in range(n-1):
    a,b = map(int,input().split()) 
    add(a,b)
dfs_root(1)
print(centroid)

#图中点的层次
"""给定一个n个点,m条边的有向图,
图中可能存在重边和自环。
所有边的长度都为1,点的编号是1-n
求出1号点到n号点的最短距离,如果从1号点无法走到n号点,输出-1
第一行包含这两个整数n,m
接下来的m行,每行包含两个整数a,b,表示存在一条从a走到b长度为一的边
输出一个整数,表示1号点到n号点的最短距离
"""
from collections import deque
#广度优先搜索
n,m = map(int,input().split())
e = []
ne = []
h = [-1]*(n+1)
st = [False]*(n+1)
idx = 0
dist = [-1]*(n+1)
#有向边
def add(a,b):
    global idx 
    e.append(b)
    ne.append(h[a])
    h[a] = idx
    idx +=1
#广度优先搜索
def bfs(start):
    queue = deque([start])
    st[start] = True 
    dist[start] =0
    
    while queue:
        u = queue.popleft()
        
        i = h[u]
        while i != -1:
            j = e[i]
            if not st[j]:
                queue.append(j)
                st[j] = True
                dist[j] = dist[u]+1
            i = ne[i]
 
 
for _ in range(m):
    a,b = map(int,input().split())
    add(a,b)
bfs(1)
print(dist[n])


     
        
        
#bfs 拓扑排序
"""给定一个n个点m条边的有向图,图中可能存在重边和自环
请输出任何一个该有向图的拓扑序列,如果拓扑序列不存在，输出-1
若一个由图中所有点构成的序列A满足,对于每个边,(x,y) 在A中x出现在y之前
则称A是该图的一个拓扑序列
第一行包含两个整数n,m
接下来的m行,每行包含两个整数x,y,表示存在一条从x到y的有向边
输出一个拓扑序列,如果不存在拓扑序列,输出-1
"""
from collections import deque
n,m = map(int,input().split())
e = [0]*m
ne = [-1]*m
h = [-1]*(n+1)
idx = 0
st = [False]*(n+1)
in_degree = [0]*(n+1)
edge_set = set()
#创建有向图
def add(a,b):
    global idx
    if (a,b) in edge_set:
        return
    e[idx] = b
    ne[idx] = h[a]
    h[a] = idx
    idx+=1
    in_degree[b]+=1
    edge_set.add((a,b))
def topsort():
    queue = deque()
    res = []
    #让所有度数为0的入队
    for i in range(1,n+1):
        if in_degree[i] == 0:
            queue.append(i)

    while queue:
        
        u = queue.popleft()
        res.append(u)
        i = h[u]
        while i != -1:
            j = e[i]
            in_degree[j] -=1
            if in_degree[j]== 0:
                queue.appen(j)
            i = ne[i]
            
    if len(res)== n:
        print(" ".join(map(str,res)))
    else:
        print(-1)     
        
for _ in range(m):
    a,b = map(int,input().split())
    add(a,b)
topsort()

#最短路


#dijkstra 朴素算法求最短路
"""给定一个n个点m 条边的有向图,图中可能存在重边和自环
所有边权都为正数,求出从一号点到n好点的最短距离,如果从一号点无法走到n号点,输出-1
第一行包含两个整数n,m
接下来的m行,每行包含三个整数x,y,z,表示存在一条从x到y的有向边,权重为z

输出一个整数,表示1号到n号的最短距离dist[n]
如果路径不存在，输出-1
"""
#稠密图，用邻接矩阵存储,用邻接矩阵初始化图
INF = float('inf')
n,m = map(int,input().split())

#邻接矩阵初始化为Inf
graph  = [[INF] * (n+1) for _ in range(n+1)]

#初始话对角线为0
for i in range(1,n+1):
    graph[i][i] = 0
    
#读取m条边
for _ in range(m):
    x,y,z = map(int,input().split())
    graph[x][y] = min(graph[x][y],z)  #处理重边，取最小值。
    
def dijkstra(n):
    dist = [INF]*(n+1)  #用来记录起点到n点的最短的距离
    visited = [False]*(n+1)
    dist[1] = 0  #起点到起点的距离为0
    
    for _ in range(n): #遍历n次
        u = -1
        for i in range(1,n+1):
            if not visited[i] and(u==-1 or dist[u] > dist[i]):
                u = i
        #当发现剩余结点不可达的时候，直接退出
        if dist[u] == INF or  u == -1 :
            break 
        visited[u] = True
        
        #松弛操作——更新距离
        for v in range(1,n+1):
                if not visited[v] and graph[u][v] != INF:
                    dist[v] = min(dist[v],dist[u]+graph[u][v])
                
    return dist[n] if dist[n] != INF else -1
print(dijkstra(n))
        
        
        
#用堆优化(稀疏的图)
import heapq

INF = float('inf')
n,m = map(int,input().split())
h = [-1]*(n+1)
e = [0]*m 
ne = [-1]*m
weight = [0]*m  #记录权重
idx = 0
def add(a,b,w):
    global idx
    e[idx] = b
    ne[idx] = h[a]
    weight[idx] = w
    h[a] = idx
    idx+=1
    
def dijkstra(n):
    dist = [INF]*(n+1)
    visited = [False]*(n+1)
    
    dist[1] = 0
    heap = [(0,1)] #初始化堆
    
    while heap:
        _,u = heapq.heappop(heap)
        if visited[u]:
            continue
        visited[u] = True
        
        i = h[u]
        while i != -1:
            j = e[i]
            w = weight[i]
            if not visited[j] and dist[j] > dist[u]+w:
                dist[j] = dist[u]+w
                heapq.heappush(heap,(dist[j],j))
            i = ne[i]
    return dist[n] if dist[n] != INF else -1
print(dijkstra(n))


#bellman-ford算法求最短路
#没有边数的限制
import sys
n,m = map(int,sys.stdin.readline().split())
edge = [tuple(map(int,sys.stdin.readline().split())) for _ in range(m)]
def bellman_ford(n,edge,start):
    INF = float("inf")
    dist = [INF]*(n+1)
    dist[start] = 0
    
    #松弛操作，循环n次,对每个边进行松弛操作   
    for _ in range(n-1):
        flag = False
        for a,b, w in edge:
            if dist[a]!= INF and dist[b] > dist[a]+w:   # 前半条语句必须存在，防止溢出
                dist[b] = dist[a]+w
                flag = True
        if not flag:  #如果将边循环之后，没有更新，提前结束(剪枝)
            break
    #检查负环
    for a,b,w in edge:
        if dist[a] != INF and dist[b] > dist[a]+w:  
            print("impossible")
            
    return dist[n] 
print(bellman_ford(n,edge,1))



#有边数限制的最短路
"""给定一个n个点m条边的有向图,图中可能存在重边和自环
存在负环，边权可能为负数,求出从一号点到n点最多经过k条边最短距离,如果从一号点无法走到n号点,输出-1
第一行包含三个整数n,m,k
接下来的m行,每行包含三个整数x,y,z,表示存在一条从x到y的有向边,权重为z

输出一个整数,表示1号到n号的最短距离dist[n]"""

"""在该算法中，不需要初始化图，仅仅需要一个结构体"""

import sys
n,m,k = map(int,sys.stdin.readline().split())
edge = [tuple(map(int,sys.stdin.readline().split())) for _ in range(m)]
def bellman_ford(n,edge,start,k):
    INF = float("inf")
    dist = [INF]*(n+1)
    dist[start] = 0
    
    #松弛操作，循环n次,对每个边进行松弛操作   
    for _ in range(k):
        backup = dist[:] #备份当前
        for a,b, w in edge:
            if backup[a]!= INF and dist[b] > backup[a]+w:   # 前半条语句必须存在，防止溢出
                dist[b] = backup[a]+w
    return dist[n] if dist[n] != INF else -1
print(bellman_ford(n,edge,1,k))




#spfa 算法
"""
给定一个n个点m条边的有向图,图中可能存在重边和自环
边权可能为负数,求出从一号点到n号点的最短距离,如果无法从1号走到n点,输出impossible
不存在负权回路
第一行包含整数n,m 
接下来m 行每行包含三个整数,x,y,z 表示x->y的边权为z
输出

"""


from collections import deque

INF = float('inf')
n,m = map(int,input().split())
h = [-1]*(n+1)
e = [0]*m 
ne = [-1]*m
weight = [0]*m  #记录权重
idx = 0
def add(a,b,w):
    global idx
    e[idx] = b
    ne[idx] = h[a]
    weight[idx] = w
    h[a] = idx
    idx+=1
    
def spfa(n,start):
    cnt =[0]*(n+1)
    dist = [INF]*(n+1)
    in_queue = [False]*(n+1)
    in_queue[start] = True 
    dist[start] = 0
    queue = deque() #初始化队列
    queue.append(start)
    
    
    
    while queue:
        u = queue.popleft()
        in_queue[u] = False
        
        i = h[u]
        while i != -1:
            j = e[i]
            w = weight[i]
            if dist[j] > dist[u]+w:  #就算是在队列中，也要更新
                dist[j] = dist[u]+w
                if not in_queue[j]:
                    queue.append(j)
                    in_queue[j] = True
                    cnt[j] = cnt[u]+1
                    if cnt[j] >= n :
                        return "负权环存在"
                    
            i = ne[i]
    return dist[n] if dist[n] != INF else "impossible"
for _ in range(m):
    u,v,w = map(int,input().split())
    add(u,v,w)
print(spfa(n,1))

#floyd 算法 多源汇最短路
def floyd(n,dist):
    
    for k in range(1,n+1):
        for i in range(1,n+1):
            for j in range(1,n+1):
                if dist[i][k] < INF  and dist[k][j] < INF:
                    dist[i][j] =min(dist[i][j],dist[i][k]+dist[k][j])
                    
                    
    return dist[n][n] if dist[n][n] < INF else -1
n,m = map(int,input().split())
INF = float("inf")
dist = [[INF]*(n+1) for _ in range(n+1)]
for i in range(1,n+1):
    dist[i][i] = 0
#读取边，进行邻接矩阵的初始
for  _ in range(m):
    u,v,w = map(int,input().split())
    dist[u][v] = min(dist[u][v],w)
print(floyd(n,dist))

 

#最小生成树
#prim 算法求最小生成树
"""给定一个n点m条边的无向图,图中可能存在重边和自环，边权可能为负数
求最小生成树的树边权重之和,如果不存在,输出impossible


输入:第一行包含两个整数n和m
      接下来m行,每行包含三个整数u,v,w
      表示u到v的边权为w

输出：最小生成树的树边权重之和
      如果不存在,输出impossible

"""
#进行初始化，邻接矩阵用来存图
n,m = map(int,input().split())
INF = float("inf")
#初始化邻接矩阵
graph = [[INF]*(n+1) for _ in range(n+1)]
for i in range(1,n+1):
    graph[i][i] = 0
    
for _ in range(m):
    a,b,w = map(int,input().split())
    graph[a][b] = min(graph[a][b],w)

def prim(graph,n):
    dist = [INF]*(n+1)
    dist[1] = 0   #存储当前点集到i 的最短边
    visited = [False]*(n+1)  #用来记录是否加入到最小生成树中
    res = 0 #用来记录最小生成树的权重
    
    for _ in range(n):
        u = -1
        for i in range(1,n+1):
            if not visited[i] and (u==-1 or dist[u] > dist[i]):
                u = i
        if dist[u] == INF:
            return "impossible"
        visited[u] = True
        res+=dist[u]  #将挑选好的放入最小生成树中，更新权重
        
        
        for v in range(1,n+1):
            if not visited[v] and graph[u][v] < dist[v]:
                dist[v] = graph[u][v] 
    return res 
             
             
             
#用堆优化
import heapq
INF = float("inf")
n,m = map(int,input().split())
e = [0]*(m*2)
ne = [-1]*(2*m)
h = [-1]*(n+1)
idx = 0
weight = [0]*(2*m)

#
def add(a,b,w):
    global idx
    e[idx] = b 
    ne[idx] = h[a]
    weight[idx] = w
    h[a] = idx
    idx += 1
    e[idx] = a
    ne[idx] = h[b]
    weight[idx] = w
    h[b] = idx
    idx += 1
    
    
def prim(n):
    dist = [INF]*(n+1)
    dist[1] = 0
    visited = [False]*(n+1)
    heap = [(0,1)]
    res = 0
    
    while heap:
        d,u = heapq.heappop(heap)
        if visited[u]:
            continue
        visited[u] = True
        res += d
        
        i = h[u]
        while i != -1:
            j = e[i]
            w = weight[i]
            if not visited[j] and dist[j] > w:
                dist[j] = w
                heapq.heappush(heap,(dist[j],j))
            i = ne[i]
    return res 

            
#kruskal算法
"""给定一个n点m条边的无向图,图中可能存在重边和自环，边权可能为负数
求最小生成树的树边权重之和,如果不存在,输出impossible


输入:第一行包含两个整数n和m
      接下来m行,每行包含三个整数u,v,w
      表示u到v的边权为w

输出：最小生成树的树边权重之和
      如果不存在,输出impossible
"""
#pa存储的x的双亲结点
def find(x,pa):
    if pa[x] != x:
        pa[x] = find(pa[x],pa)
    return pa[x]
def union(x,y,pa):
    x = find(x,pa)
    y = find(y,pa)
    pa[x] = y  #将x的双亲结点指向y
    
n,m = map(int,input().split())
edges = [tuple(map(int,input().split())) for _ in range(m)]
edges.sort(lambda x :x[2]) #按照权重进行排序

def krusakal(edges,n):
    #并查集的初始化
    pa =list(range(n+1))
    res =0 #用于计算当前最小生成树的权重
    edge_cnt = 0  #用于计算当前最小生成树的边数
    
    for a,b,w in edges:
        if find(a,pa) != find(b,pa):#说明这两个点不连通
            union(a,b,pa)
            res+=w
            edge_cnt+=1
        if edge_cnt == n-1:
            return res
    return "impossible"
print(krusakal(edges,n))
    
    
    
#二分图


#二分染色+dfs 
"""给定一个n点m条边的无向图,图中可能存在重边和自环
判断这个图是否为二分图
第一行包含两个整数n,m 
接下来m行,每行包含两个整数x,y,表示x和y之间有一条边
输出格式为 "Yes" 或者 "No"
"""

n,m = map(int,input().split())
e = [0]*(2*m)
ne = [-1]*(2*m)
h = [-1]*(n+1)
idx = 0 

def add(a,b):
    global idx
    e[idx] = b
    ne[idx] = h[a]
    h[a] = idx
    idx +=1
    e[idx] = a
    ne[idx] = h[b]
    h[b] = idx
    idx +=1
def is_bipartite(n):
    color = [-1]*(n+1)  #类似于标记，-1表示未染色
    
    
    def dfs(u,c):
        color[u] = c #进行染色
        
        
        i = h[u]
        while i != -1:
            j = e[i]
            #看j的染色情况
            
            if color[j] == -1:  #如果没有染色
                if not dfs(j,1-c):
                    return False
            elif color[j] == c:  #如果已经染色了，但是和当前点的颜色相同
                return False 
            i = ne[i]
        return True 
    
    for i in range(1, n + 1):
        if color[i] == -1:  # **若当前点未染色**
            if not dfs(i, 0):  # **从 `i` 开始染色，初始颜色为 `0`**
                return "NO"
    return "YES"        
        
        
        
#匈牙利算法
"""给定一个二分图,其中左半部半含n1 个点,编号(1-n1)右半部分包含n2 
个点,编号为(1-n2),二分图中包含m 条边
匹配:边集的任意两条边都不依附同一个点,成为一个匹配
所有匹配中含匹配数最多的一组匹配被称之为最大匹配数
第一行包含3个整数,n1,n2,m 
接下来的m行,每行包含两个整数x,y,表示左半部分的x点和右半部分的y点之间有一条边
输出一个整数，表示最大匹配数

"""
N = 510
M =100010
e = [0]*M
ne = [-1]*M
h = [-1]*N
idx = 0
#虽然是无向图，但只用构造成左边指向右边的有向图即可
def add(a,b):
    global idx
    e[idx] = b
    ne[idx] = h[a]
    h[a] = idx
    idx+=1
def find(u):
    #尝试为左边的每一个点在右边找到一个可以匹配的点
    i = h[u]  #获取左节点u的第一条邻接边
    while i != -1: #遍历u的所有邻接边
        j  = e[i]  
        if not st[j]:  #如果j 在本轮没有被访问过
            st[j] = True #标记
            if match[j] == 0 or find(match[j]):  #递归让原来的匹配j的点重新匹配
                match[j] = u
                return True
        i = ne[i]
    return False
n1,n2,m = map(int,input().split())
match = [0]*(n2+1)  #下标代表右边的点，值代表左边的点
res = 0
for _ in range(m):
    a,b = map(int,input().split())
    add(a,b)
    
#对每个左边的节点尝试    
for i in range(1,n1+1):
    st = [False]*(n2+1)
    if find(i):
        res+=1
print(res)


