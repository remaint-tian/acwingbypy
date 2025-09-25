
#用静态数组实现链表功能
e = [0]*1010  #存储节点值
ne = [0]*1010  #存储“下一个节点” 的索引 ——> next
idx = 0  #作为新节点的存储索引
head = -1  #头节点指向的下标
cnt = 0  

#获取index 位置的值
def get(index):
    global head, ne, e, cnt
    if index < 0 or index >= cnt:
        return -1
    i = head
    for _ in range(index):  #遍历找到index的位置
        i = ne[i]
    return e[i]

def addAtHead(val):
    global head, ne, e, idx, cnt
    e[idx] = val  
    ne[idx] = head 
    head = idx 
    idx += 1
    cnt += 1

"""
#在index 位置插入一个节点
def addAtIndex(index, val):
    global head, ne, e, idx, cnt
    e[idx] = val 
    ne[idx] = ne[index]
    ne[index] = idx
    idx+=1

"""


   
def addAtTail(val):
    addAtIndex(cnt, val)
#在index 之前插入一个节点
def addAtIndex(index, val):
    global head, ne, e, idx, cnt
    if index > cnt:
        return 
    if index <= 0:
        addAtHead(val)
        return 
    
    i = head 
    for _ in range(index-1):
        i = ne[i]
        
    
    e[idx] = val 
    ne[idx] = ne[i]
    ne[i] = idx 

    idx += 1
    cnt += 1
#删除下标是index 的节点
def deleteAtIndex(index) :
    global head, ne, cnt
    if index <0 or index >= cnt:
        return 
    if index == 0:
        head = ne[head]
        return 
    
    cnt -= 1
    
    i = head
    for _ in range(index-1):
        i = ne[i]
        
    
    ne[i] = ne[ne[i]]  #ne[i] 是要删除的节点，所以用ne[ne[i]] 来指向要删除的节点的下一个节点
"""ne[index] = ne[ne[index]]"""




#双向链表
e = [0]*1010
ne = [-1]*1010
prev = [-1]*1010
idx = 0
cnt = 0
head = -1
tail = -1
#获取index 位置的值
def get(index):
    global head, ne, e, cnt
    if index < 0 or index >= cnt:
        return -1
    i = head
    for _ in range(index):  #遍历找到index的位置
        i = ne[i]
    return e[i]

def addAtHead(val):
    global e,ne,prev,idx,cnt,head,tail 
    e[idx] = val
    #将新节点的前后指针更新
    ne[idx] = head
    prev[idx] = -1
    
    if head != -1: #如果链表不为空
        prev[head] = idx
    else:
        tail = idx    
    
    
    head = idx 
    idx+=1
    cnt+=1
    
    
def addAtTail(val):
    addAtIndex(cnt,val)
    return
    
    
#在index 之前插入一个节点   
def addAtIndex(index, val):
    global e,ne,prev,idx,cnt,head,tail
    if index > cnt:
        return 
    if index <=0:
        addAtHead(val)
        return
    i = head
    for _ in range(index-1):
        i = ne[i]
    e[idx] = val
    ne[idx] = ne[i]
    prev[idx] = i 
    prev[ne[i]] = idx
    ne[i] = idx
    idx+=1
    cnt+=1
    
#删除下标是index 的节点 
def deleteAtIndex(index) :
    global e,ne,prev,idx,cnt,head,tail
    if index <0 or index >= cnt:
        return 
    if index == 0:
        head  = ne[head]
        if head != -1:
            prev[head] = -1
        else:
            tail = -1
        return 
    
    cnt-=1
    i = head
    for _ in range(index-1):
        i = ne[i]
    ne[i] = ne[ne[i]]
    if ne[ne[i]] != -1:  #如果删除的节点的下一个节点存在，那么还需要更改prev
        prev[ne[[i]]] = i
    else:
        tail = i 
    
    
    
#数组模拟栈
st = [5,1,4]

#添加一个元素
st.append(3)

#用pop取出栈顶元素
top = st.pop()
print(top)
#输出：3
#clear 请空栈
st.clear()

stack = []

# 入栈（push）
def push(x):
    stack.append(x)

# 出栈（pop）
def pop():
    if not is_empty():
        return stack.pop()
    return None  # 栈为空时返回 None

# 取栈顶元素（top）
def top():
    if not is_empty():
        return stack[-1]
    return None  # 栈为空时返回 None

#判断栈是否为空
def is_empty():
    return len(stack) == 0


#数组模拟队列
from collections import deque

#新建一个 deque，并初始化内容为 [1, 2, 3]
queue = deque([1, 2, 3])

#左端入队（push 到队列左侧）
queue.appendleft(4)

#右端入队（push 到队列右侧）
queue.append(5)

#左端出队（FIFO：队列的正确出队方式）
queue.popleft()

#取队列头部元素（队首）
front = queue[0]

#取队列尾部元素（队尾）
back = queue[-1]

#打印队列
print(list(queue))
print(f"队首元素: {front}")
print(f"队尾元素: {back}")


     

#单调递增栈
def monotonic_stack(arr):
    stack = []
    res = []
    for x in arr:
        while stack and stack[-1] > x: #如果栈顶元素大于当前元素，那么栈顶元素出栈，该元素入栈
            stack.pop()
        stack.append(x)
        res.append(stack[:])
    return res


#单调队列
def monotonic_queue(arr):
    from collections import deque
    q = deque()
    res = []
    
    for x in arr:
        while q and q[-1] > x:  # 🔹 确保队列单调递增
            q.pop()
        q.append(x)
        res.append(list(q))  # 记录每一步的队列状态
    
    return res

#测试
arr = [3, 1, 4, 2, 5]
print(monotonic_queue(arr))


#找最右边的最近的最大值（）
"""单调递减栈的应用
当栈顶遇到一个大于本身的元素,出栈
栈中储存的是下标
"""
def find_right_max(arr):
    stack = []
    res = [] 
    for i in range(len(arr)):
        while stack and arr[stack[-1]] < arr[i]:
            res[stack.pop()] = arr[i]
        stack.append(i)
    return res
    
    
    
    
#找最左边的最近的最小值
"""单调递增加栈
保持栈是递增的
也就是我在遍历arr 的时候，如果栈顶对应的元素，大于我此时遍历的元素，那么出栈
出完栈之后，如果栈不为空，栈顶元素就是最小的元素
"""
def find_left_min(arr):
    stack = []
    res = [-1]*len(arr) 
    for i in range(len(arr)):
        while stack and arr[stack[-1]] > arr[i]:
            stack.pop()
        #弹出去之后还要判断是否为空，如果栈是空的，那么栈顶元素左边没有比他小的元素    
        if stack :    
            res[i] = arr[stack[-1]]  
        stack.append(i)
    return res

nums = [2, 1, 2, 4, 3]
print(find_left_min(nums))


#滑动窗口最大值
"""给定一个数组nums ,和窗口大小k,找到每个窗口中的最大值
用固定长度的队列来维护固定长度的数组
要找最大值,将队列维护成递减,那么每个恒定长度的队列中,对首元素就是最大值

"""
from collections import deque
def max_sliding_window(nums,k):
    d = deque()
    res = []
    n = len(nums)
    
    for i in range(n):
        while d and nums[d[i]]  < nums[i]:
            d.pop()   #维护递减
        d.append(i)
        #如果当前对长度大于k,那么队首元素出队
        if i-d[0]>=k:
            d.popleft()
        #当i大于等于k-1时，记录答案
        if i >= k-1:
            res.append(nums[d[0]])
    return res        
nums = [1,3,-1,-3,5,3,6,7]
k = 3
print(max_sliding_window(nums,k))
"""
[3,-1]     [3]

[3,-1,-3]  [3,3]

[5]   [3,3,5]

[5,3]   [3,3,5,5]

[6]    [3,3,5,5,6]

[7]  [3,3,5,5,6,7]
            
"""  





        
#计算前缀函数
#朴素算法
"""
循环计算i pi[i] 的值,初始pi[0] = 0
j 从当前i 开始循环尝试
如果当前长度下真前缀和真后缀相等,记录当前长度;否则j-=1,直到j = 0
如果 j  = 0 ,仍然没有, pi[i] = 0 i+= 1

"""
def prefix_function(s):
    n = len(s)
    pi = [0]*n
    for i in range(1,n):
        for j in range(i,-1,-1):
            if s[0:j] == s[i-j+1:i+1]:  #这里比较的个数都为 j-1个字符
                pi[i] = j
                break
    return pi

#优化1——>相邻的前缀函数值至多增加1
def prefix_function(s):
    n = len(s)
    pi = [0]*n
    for i in range(1,n):
        for j in range(pi[i-1],-1,-1):
            if s[0:j] == s[i-j+1:i+1]:
                pi[i] = j
                break   
    return pi 
#优化2->kmp
def prefix_function(s):
    j = 0  #当前匹配的前缀长度
    n = len(s)
    pi = [0]*n

    for i in range(1,n):
        while j > 0 and s[i] !=s[j]: #如果不匹配,那么j 回退
            j = pi[j-1]  #有些类似kmp 中的后退
        
        if s[i] == s[j]:
            j+=1
        pi[i] = j   #记录当前匹配长度
        
        
    return pi       


#kmp算法经典写法
"""给定一个模式串S和文本串P,所有字符串只包含大小写英文字母以及阿拉伯数字
求出模式串再文本串中所有出现的位置的起始下标

"""     
def kmp(s,p):
    pi = prefix_function(p)  #模式串的前缀函数
    n1 ,n2 = len(s),len(p)
    res = []
    j = 0   #模式串的当前匹配位置
    for i in range(n1):
        #不匹配：j 回退
        while j >0 and s[i] !=p[j]:
            j = pi[j-1]
        #匹配 ；j+=1
        if s[i] == p[j]:
            j+=1
        #当找到一个完全匹配的记录
        if j == n2:   # j == n2 而不是j == n2-1 因为当最后一位匹配（j = n2-1），j+=1 ——> j == n2
            res.append(i-n2+1)  #记录起始位置
            j = pi[j-1]  #继续匹配
    return res

#kmp优化
"""将模式串与文本串串联,直接算新字符串的前缀函数
如果前缀函数中存在模式串的长度,说明模式串是文本串中的字串，可以推出他的位置
"""
def find_occurrences(t,s):
    cur = s+'#'+t
    sz1,sz2 = len(t),len(s)
    res = []
    lps = prefix_function(cur)
    for i in range(sz2+1,sz1+sz2+1):
        if lps[i] == sz2:
            res.append(i-2*sz2) 
    return res 



#trie树
"""维护一个字符串集合，支持两种操作：
LX向集合中插入一个字符串;
QX向集合中查询一个字符串在集合中出现次数。
第一行包含整数N代表操作数
接下来N行,每行包含一个操作指令,格式为LX或者QX
字符串以小写英文字母

son[n][26],cnt[n],idx

"""

N = 100010
son = [[0]*26 for _ in range(N)]  
cnt = [0]*N  #记录以该节点结尾的字符串的个数
idx = 0   #Trie 树当前节点索引

#插入操作
def insert(s):
    global idx
    p = 0 #从根节点开始
    for cha in s :
        u = ord(cha)-ord('a')
        if son[p][u] == 0:
            idx+=1
            son[p][u] = idx #存储该字符的子节点编号
        p = son[p][u]  #不能是 p = idx 因为idx 是全局变量，会改变
    cnt[p]+=1 

#查询操作
def search(s):
    p = 0
    for cha in s:
        u = ord(cha)-ord('a')
        if son[p][u] ==0:
            return False
        p = son[p][u]
    return cnt[p] > 0     #最后一个字符的cnt :0/>0 对应TRUE/FALSE

#删除操作
def delete(s):
    p = 0
    if not search(s):
        return False
    for cha in s:
        u = ord(cha)-ord('a')
        p = son[p][u]
    cnt[p]-=1   #事实上不能直接删除，因为可能有其他字符串是以这个字符串为前缀的，但是我们可以更改这个标记
    return True

#最大异或对
"""在给定的N个整数a1,a2,a3...中选出两个进行异或运算，得到的结果最大是多少？"""




#并查集
"""一共有n个数,编号为1-n,初始时每个数各自在一个集合中
接下来进行m个操作,操作共有两种：
Mab 合并a,b所在的两个集合,如果a,b已经在同一个集合中,则忽略这条操作
Qab 询问a,b是否在同一个集合中

第一行输入整数n和m
接下来m行,每行包含一个操作指令,格式如题目描述
对于每个询问指令,输出一行,如果a,b在同一个集合中输出YES,否则输出NO
"""

#初始化

def dsu(n,pairs):
    pa = list(range(n))
    for p in pairs:
        if p[0] == 'Mab':
            union(p[1],p[2],pa)
        else:
            if find(p[1],pa) == find(p[2],pa):
                print('YES')
            else:
                print('NO')
    
def find(x,pa):
    if pa[x]!=x:
        pa[x] = find(pa[x], pa)
    return pa[x]

def union(x,y,pa):
    pa[find(x,pa)] = find(y,pa)  



#堆

#小顶堆的实现
import heapq 
def heap_sorted(m,arr):
    res = []
    heapq.heapify(arr)
    for _ in range(m):
        res.append(heapq.heappop())
    return res
n ,m = map(int,input().split())
arr = list(map(int,input().split()))
res = heap_sorted(m,arr)
for i in res:
    print(i,end = ' ')
    
#不使用封装函数heapq


def init_heap(arr):
    n = len(arr)
    for i in range(n//2-1,-1,-1):  #从最后一个非叶子节点开始，因为一个叶子节点本身是一个堆
        down(i,arr,n)    
            
def down(i,arr,size):

    while True :
        smallest = i
        left = i*2+1
        right = i*2+2
        
        if left < size and arr[left] < arr[smallest]:
            smallest = left
        if right < size and arr[right] < arr[smallest]:
            smallest = right
        if smallest == i:
            break
        arr[i],arr[smallest] = arr[smallest],arr[i]
        i = smallest  #继续向下调整
    
def up(i,arr):

    while i:
        parents = (i-1 )//2
        if parents > 0 and arr[parents] >arr[i]:
            arr[parents],arr[i] = arr[i],arr[parents]
            i = parents
        else:
            break 
        
        
def push(x):
    arr.append(x)
    up(len(arr)-1)
    
    
def pop():
    if len(arr)==0:
        return None
    top = arr[0]
    arr[0] = arr[-1]
    arr.pop()
    
    if len(arr)>1:
        down(0)
    return top


#堆排序
"""给定一个长度为n的整数数列,从小到大输出前m 小的数
第一行包含整数n,m 
第二行包含n个整数,表示整数数列
"""
def heap_sort(arr):
    n = len(arr)
    
    for i in range(n//2-1,-1,-1):
        down(i,arr,n)
    
    #将堆顶元素与堆尾元素互换，维护最大堆
    for i in range(n-1,-1,-1):
        arr[0],arr[i] = arr[i],arr[0]
        down(0,arr,i) #堆的范围是递减的，只处理剩下的部分
        
def down(i,arr,size):
    #维护大顶堆
    while True:
        maxi = i
        left = i*2+1
        right = i*2+2

        if left < size and arr[maxi] < arr[left]:
            maxi = left
        if right < size and arr[maxi] < arr[right]:
            maxi = right
        if maxi == i:
            break
        arr[maxi],arr[i] = arr[i],arr[maxi]
        i = maxi 
arr = [5,3,8,4,2,6,1]
heap_sort(arr)




#哈希表


#模拟散列表 
"""维护一个集合,支持两种操作
1. Lx 插入一个数
2. Qx 询问数x是否在集合中出现过

现在进行N次操作,对于每个询问操作输出对应的结果
"""
mod = 100010
e = [0]*mod   #存储元素
ne = [0]*mod  #存储下一个节点的索引
idx = 0
h = [-1]*mod  #用于储存每个桶的头指针

def insert(x):
    #头部插入元素
    global idx
    k = (x%mod+mod)%mod  #让余数为负数的情况变成正数
    e[idx] = x
    ne[idx] = h[k]
    h[k] = idx 
    idx+=1    
def search(x):
    #查询
    k = (x%mod+mod)%mod
    i = h[k]
    while i != -1:
        if e[i] == x:
            return True
        i = ne[i]
    return False 


#开放寻址法
mod = 200020
h = [-1]*mod 

def insert(x):
    k = (x%mod+mod)%mod
    while h[k] != -1 and h[k]!= x:
        k = (k+1)%mod 
    h[k] = x 
    
def find(x):
    k = (x%mod+mod)%mod
    while h[k] != -1:
        if h[k] != x:
            k = (k+1)%mod 
        else:
            return True 
    return False 
        
    
    
#字符串的前缀哈希法 
mod =10**9+7
base = 131

def computer_prefix_hash(s):
    n = len(s)
    h = [0]*(n+1) #哈希函数h[i] 表示s[0:i] 的哈希值
    p = [1]*(n+1)  #幂数组p[i] = base*i
    
    for i in range(1,n+1):
        h[i] = (h[i-1]*base+ord(s[i-1]))%mod
        p[i] = p[i-1]*base%mod
    return h,p
def get_substring_hash(l,r,h,p):
    return (h[r+1]-h[l]*p[r-l+1]%mod +mod)%mod
    


#数组元素的目标和
"""给定两个升序排列的有序数组A和B,以及一个目标值x
数组下标从0开始
请你找到两个数A[i] + B[j] = x 返回对(i,j)  这里确保只有唯一解
"""
#针对两个序列的双指针
def  find_pair(A,B,x):
    i,j  = 0,len(B)-1
    for i in range(len(A)):
        while j >= 0 and A[i]+B[j] > x:
            j-=1
        if j >= 0 and A[i]+B[j] == x:
            return i,j  
        
    

