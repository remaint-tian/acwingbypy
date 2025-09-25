# 区间问题

#区间选点问题
"""给定N个闭区间[ai,bi]，请你在数轴上选择尽量少的点，使得每个区间内至少包含一个选出的点。
输出选择的点的最小的数量
位于区间端点的点也算在区间内

第一行包含整数N,表示区间的数量。
接下来的n行,包含两个整数ai,bi,表示区间[ai,bi]。

输出一个整数，表示最少选择的点的数量。
"""
n = int(input())
arr = list(tuple(map(int,input().split())) for _ in range (n))
arr.sort(key = lambda x : x[1]) #按照每个区间的右端点排序
cnt = 0 #记录点的数量
cur = float("-inf") #用于记录当前的点的大小
for a,b in arr:
    if cur < a :
        cur = b
        cnt+=1
print(cnt)


#最大不相交数量
"""
给定N个闭区间[ai,bi]，请你在数轴上选择尽量多的区间，使得选中的区间之间互不相交。
第一行包含整数N,表示区间的数量。
接下来的n行,包含两个整数ai,bi,表示区间[ai,bi]。

输出一个整数，表示选择的区间的数量。
"""
n = int(input())
arr = list(tuple(map(int,input().split())) for _ in range (n))
arr.sort(key = lambda x : x[1]) #按照每个区间的右端点排序
cnt = 0 #记录区间的数量
#互不相交要求上一个端点小于下一个区间的左端点
cur = float("-inf")
for a,b in arr:
    if cur < a : #如果当前的右端点小于下一个区间的左端点
        cur = b
        cnt+=1
print(cnt)




#区间分组
"""给定N个闭区间[ai,bi]，请你将这些区间划分成若干组，使得：
使得每组内部的区间两两之间没有交集
并且使得组数尽可能的小
第一行有含整数N,表示区间的数量。
接下来的n行,包含两个整数ai,bi,表示区间[ai,bi]。

输出一个整数，表示划分的组的数量。



"""

#用小顶堆来优化
import heapq 
n = int(input())
arr = list(tuple(map(int,input().split())) for _ in range(n))

arr.sort(key = lambda x :x[0])
heap = []

for a,b in arr:
    if heap and heap[0] < a:   #栈不为空，而且栈顶元素    而且没有交集可以放入
        heapq.heappop(heap)
    heapq.heappush(heap,b)  


#区间覆盖
"""给定N个闭区间[ai,bi]  以及一个线段区间[s,t]
请你选择尽量少的区间,将指定线段区间完全覆盖
第一行包含两个整数,s,t,表示线段的两个端点。
第二行包含整数N,表示区间的数量
接下来的n行,包含两个整数ai,bi,表示区间[ai,bi]。
输出一个整数，表示最少区间的数量。
"""

#快速查找所有区间中，左端点小于s 的且右边区间最大的区间
s,t = map(int,input().split())
n = int(input())
arr = list(tuple(map(int,input().split())) for _ in range(n))
arr.sort(key = lambda x :x[0])

res = 0
i  = 0
while s < t :
    temp = s
    while i < n and arr[i][0] == s:  #左端点小于s
        temp = max(temp,arr[i][1])
        i+=1
    if temp == s:
       print(-1)    #没有可以覆盖的区间
        
         
    s = temp
    res+=1
print(res)


#huffman树
"""合并果子
任意挑选两堆进行合并，消耗的体力为两堆的重量之和
求最小的体力消耗
求局部最优解,每次都从最小的两堆中挑选
"""


"""一个思路是
维护一个小顶堆,每次取出两个堆顶元素
而后新的合并的入堆
直到堆的大小为1
"""

import heapq

n = int(input())
arr = list(map(int,input().split()))
heapq.heapify(arr)  #实现小顶堆
res = 0
while len(arr) > 1:
    a,b = heapq.heappop(arr),heapq.heappop(arr)
    heapq.heappush(arr,a+b)
    res += a+b
print(res)
    
    
    
#排队打水
"""有n个人排队打水到一个水龙头打水,第i个人打水所需的时间为ti
每个人打水的时间都是不同的,所以打水的顺序会影响到每个人的等待时间
怎么排序才能使所有人的等待时间最小？
第一行包含整数n,表示有n个人排队
第二行包含n个整数,其中第i个整数表示第i个人装满水桶所需的时间
输出最小的等待时间
3 6 1 4 2 5 7
"""

"""
每个人的等待时间是前面所有人的时间之和——> 前缀和
而后算总共等待时间,将前缀和数组相加
3 6 1 4 2 5 7

——>
3*6 + 6*5 + 1*4 + 4*3 + 2*2 + 5*1 + 7*0 所需要的时间


"""

n = int(input())
arr = list(map(int,input().split()))
arr.sort()

res = 0
for i in range(n):
    res +=arr[i]*(n-i-1)
print(res)

#货舱选址
"""在一个数轴上,有N家商店,他的坐标是A1-AN
现在需要在数轴上建立一家货仓,使得货仓到每家商店的距离之和最小
求最小的距离之和
第一行整数N
第二行N个整数A1-AN

选择商店中的中位数 ——> 排序后的中位数
"""
n = int(input())
#中位数即使——》 arr[n//2]
arr = list(map(int,input().split()))
res = 0
for i in range(n):
    res+=abs(arr[i]-arr[n//2])
    
print(res)


#耍杂技的牛

"""
叠罗汉
站在彼此身上，有自己的重量和自己的强壮
风险值： 身上所有的牛的重量之和减去自己的强壮程度
确定奶牛的排序,使得所有奶牛的风险值最大的最小

"""
n =int(input())

arr = [tuple(map(int,input().split())) for  _ in range(n)]
arr.sort(key = lambda x : x[0]+x[1])  #从小到大排序

#计算最大的风险值
aci = float("-inf")
sumn_w = 0
for i in range(n):
    
    aci = max(aci,sumn_w - arr[i][1])
    sumn_w += arr[i][0]
    #注意上面两行的顺序， 我们首先排的是站在最上面牛，它上面没有牛
print(aci)