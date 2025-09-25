#背包问题
## 0-1 背包问题
"""有N件物品和一个容量为V的背包,每件物品只能使用一次
第i件物品的体积是vi 价值是wi
求解将哪些物品装入背包，可是这些物品的总体积不超过背包容量,且总价值最大
第一行有两个整数,N V
接下来的N行,每行有两个整数,vi wi
输出一个整数,表示最大价值
"""
#二维数组
n,V = map(int,input().split())
v = [0] #存储体积
w = [0]  #存储价值
for _ in range(n):
    a,b = map(int,input().split())
    v.append(a)
    w.append(b)

#初始化dp数组
f = [[0]*(V+1) for _ in range(n+1)]
for i in range(1,n+1):
    for j in range(1,V+1):
        f[i][j] = f[i-1][j]
        if j >= v[i]: #如果剩余的背包容量大于当前物品的体积
            f[i][j] = max(f[i-1][j],f[i-1][j-v[i]]+w[i])
print(f[n][V])

#一维数组优化
n,V = map(int,input().split())
v = []
w = []
for _ in range(n):
    a,b = map(int,input().split())  
    v.append(a)
    w.append(b)
f = [0]*(V+1)
for i in range(n):
    for j in range(V,v[i]-1,-1):
        f[j] = max(f[j],f[j-v[i]]+w[i])
print(f[V])


#完全背包问题
"""物品可以选择多次"""
#二维数组
n,V = map(int,input().split())
v = [0] #存储体积
w = [0]  #存储价值
for _ in range(n):
    a,b = map(int,input().split())
    v.append(a)
    w.append(b)
    
    
dp = [[0]*(V+1) for _ in range(n+1)]

for i in range(1,n+1):
    for j in range(1,V+1):
        #不枚举k，而是用上一行的结果更新本次结果
        if j >= v[i]:
            dp[i][j] = max(dp[i-1][j],dp[i][j-v[i]]+w[i])
        else:
            dp[i][j] = dp[i-1][j]
print(dp[n][V])


#多重背包问题
"""有n种物品和一个容量为V的背包,第i种物品最多有
si件可用,没件的体积为vi,价值为wi
求解将哪些物品装入背包,可使这些物品的体积不超过背包容量,且总价值最大

第一行有两个整数n,V
接下来n行,每行有三个整数vi,wi,si
输出一个整数,表示最大价值


"""

#朴素二维算法
n,V = map(int,input().split())
v = [0]
w = [0]
s = [0]
for _ in range(n):
    a,b,c = map(int,input().split())
    v.append(a)
    w.append(b)
    s.append(c)
    
dp = [[0]*(V+1) for _ in range(n+1)]
for i in range(1,n+1):
    for j in range(1,V+1):
        dp[i][j] = dp[i-1][j]
        for k in range(1,min(j//v[i],s[i])+1):
            dp[i][j] = max(dp[i][j],dp[i-1][j-k*v[i]]+k*w[i])
print(dp[n][V])


#一维算法
n,V = map(int,input().split())
v = []
w = []
s = []
for _ in range(n):
    a,b,c = map(int,input().split())
    v.append(a)
    w.append(b)
    s.append(c)
dp = [0]*(V+1)




#二进制优化

n,V = map(int,input().split())

items = []
#求解一下k的值
for _ in range(n):
    a,b,c = map(int,input().split())
    k = 1
    while c >=k:
        items.append(a*k,b*k)
        c-=k
        k<<=1  #k*=2
    if c > 0:
        items.append((a*c,b*c))

#同一跑背包问题
dp = [0]*(V+1)
for v,w in items:
    for j in range(V,v-1,-1):  #仍然是倒序遍历
        dp[j] = max(dp[j],dp[j-v]+w)
print(dp[V])


#分组背包
    
"""有N个物品,和一个背包V,每组物品有若干个，同一组的物品最多只能选一个
每件物品的体积是vij 价值是wij
其中i是组号,j是组内编号。
求解将那些物品装入背包，可使这些物品的体积不超过背包容量,且总价值最大
第一行有两个整数N,V
记下来有n组数据
每组数据的一个整数是 si 表示第i组的物品数量
接下来si行,每行两个整数vij,wij
输出一个整数表示最大价值
"""

n, V = map(int,input().split())
groups = []
#处理输入
for _ in range(n):
    s = int(input())
    items = []
    for _ in range(s):
        v,w = map(int,input().split())
        items.append((v,w))
    groups.append(items)
        
        
dp = [0]*(V+1)
for item in groups :
    for j in range(V,-1,-1):
        max_value = dp[j] #初始化为不选择该组
        for v,w in item:
            if  j >= v:
                max_value = max(max_value,dp[j-1]+w)  #比较所有的物品
        dp[j] = max_value #更新dp[j]
print(dp[V])




#线性dp

#数字三角形
"""给定一个如下图所示的数字三角形,从三角形的顶部走到底部,求经过的数字的最大和
每次可以走到下一行的相邻数字,也就是可以移动到左下方或者右下方的结点
第一行包含整数n,代表数字三角形的行数
接下来n行,每行有若干整数,代表这个三角形中的数字
输出一个整数,表示答案
"""
n = int(input())
triangle = []
for _ in range(n):
    triangle.append(list(map(int,input().split())))
    
dp = [[0]*(n+1) for _ in range(n+1)]



for i in range(1,n+1):
    for j in range(1,i+1):
        dp[i][j] = max(dp[i-1][j-1],dp[i-1][j])+triangle[i-1][j-1]  #这里triangle 的下表是从0开始的


#最终我们要遍历最后一行，然后取其中的最大值

max_value = dp[n][1]
for j in range(2,n+1):
    max_value = max(max_value,dp[n][j])    
print(max_value)




#最长上升子序列
"""给定一个长度为n的数列,求数值严格单调上升的子序列的长度为多少
第一行包含整数N
第二行包含n个整数,表示完整序列
输出一个整数,表示最大长度
7
3 1 2 1 8 5 6
4
"""
n = int(input())
nums = list(map(int,input().split()))
dp = [1]*(n)

for i in range(n):
    for j in range(i):
        if nums[i] > nums[j]:
            dp[i] = max(dp[i],dp[j]+1 )
        
        
print(max(dp))

"""
如果我们记录路径,可以用prev数组来记录
prev[i] = j 表示i 的钱一个位置是j

"""
n= int(input())
nums = list(map(int,input().split()))
dp = [1]*n
prev = [-1]*n
for i in range(n):
    for j in range(i):
        if nums[i]> nums[j]:
            if dp[j]+1 > dp[i]:
                prev[i] = j
                dp[i] =dp[j]+1 
                
                
max_len = max(dp)
end = dp.index(max_len)
path = []

while end != -1:
    path.append(nums[end])
    end = prev[end]
    
print(max_len)
print(*path[::-1])



#最长公共子序列

"""给定两个长度分别为N,M的字符串A,B,求两个字符串的最长公共子序列的长度
第一行输出两个整数N,M
第二行包含一个长度为N的字符串A
第三行包含一个长度为M的字符串B

输出一个整数表示最长公共子序列的长度
"""
n,m = map(int,input().split())
a = input().split()
b = input().split()
dp = [[0]*(m+1) for _ in range(n+1)]

for i in range(1,n+1):
    for  j in range(1,n+1):
        if a[i-1] == b[j-1]:
            dp[i][j] = dp[i-1][j-1]+1
        else:
            dp[i][j] = max(dp[i-1][j],dp[i][j-1])
print(dp[n][m])


#编辑距离
"""给定n个长度不超过10的字符串以及m次询问,每次询问给出一个字符串和一个操作上线
对于每次询问,请你求出给定的n个字符串中有多少个字符串可以在上线操作次数内讲过操作变成询问给出的字符串
每个对字符串进行的单个字符的插入删除,替换作为一次操作
第一行包含两个整数n,m
接下来n行,每行一个字符串,表示给定的字符串
接下来m行,每行一个字符串和一个整数,表示一次询问
字符串中只包含小写字母,且长度不超过10
""" 






#区间dp
#石子合并
"""设有N堆石子排成一排,其编号为1,2,3,....N
每堆石子有一定质量,可以用一个整数来描述,现在将着N堆石子合并成为一堆
每次只能何必跟相邻的两堆石子,合并的代价为这两堆石子的质量之和,合并之后与这两对石子相邻的石子

将和新堆相邻,合并时由于选择的顺序不同合并的总代价也不相同找到一种合理的方法，是总的代价最小
输出最小代价。
假设有四堆石子 1 3 5 2,
我们可以先合并1和3,代价为4,新序列为4 5 2
然后合并4和5,代价为9,新序列为9 2
最后合并9和2,代价为11,新序列为11
总代价为4+9+11=24

输入: 第一行先输入一个数N表示石子的堆数,第二行N个数表示每堆石子的质量(均不超过100)
输出: 输出一个整数,表示最小代价

每次只能合并相邻的两个


"""
from itertools import accumulate
N = int(input())
w = list(map(int,input().split()))

#初始化dp
#因为要求最小值，所以初始化为无穷大
INF = float('inf')
dp = [[ INF]*(N+1) for _ in range(N+1)]
#前缀和，因为要求区间和——> 作为代价，前缀和更好计算
prefix_sum  = list(accumulate(w,initial=0))
for length in range(2,n+1):
    for l in range(1,n-length+2):  #最后下标是 n 但是length 长度的下标length-1  ： n-(length-1) 最后能娶到这个数，再加1
        r = l+length-1
        for k in range(l,k):
            dp[l][r] = min(dp[l][r],dp[l][k]+dp[k+1][r]+prefix_sum[r+1]-prefix_sum[l])

print(dp[1][N])


#数位统计dp

#计数问题
"""给定两个数A,B,求在区间[A,B]中,数字0-9各出现了多少次
输入:包含多组测试数据
每行测试数据包含一行,包含两个整数A,B(1<=A<=B<=10^9)
输出:对于每组测试数据,输出一行
每行包含10个用空格隔开的数字,代表0-9出现的次数

"""

"""
因为是多组数据
替换成求1-n 中某个数字出现的次数,而后用前缀和的思想计算a-b中某个数字出现的次数
然后将这这个数字遍历为[0-9]


"""
dp = [0]*15
mi = [1]*15

for i in range(1,14):
    dp[i] = dp[i-1]*10 +mi[i-1]
    mi[i] = mi[i-1]*10
    
def solve(n):
    ans = [0]*10
    if n <= 0 :
        return ans
    
    #用一个数组储存当前数字的每一位
    a = [0]*15
    
    tmp = n 
    len_ = 0
    
    """假设n = 12345"""
    #将n取出，由个位数依次往下
    while n :
        len_+=1
        a[len_] = n%10
        n//10
    """a=[0,5, 4, 3, 2, 1]"""
    #对每一位遍历
    for i in range(len_,0,-1): #从高位往下递推
        digit = a[i]
        #高位部分的计算
        for j in range(10):
            ans[j] +=dp[i-1]*digit   
        """
        高位部分的贡献
        假设此时 digit = 2
        为千位,那么 0000-1999 中每个数字出现的次数为 dp[3]*2
        
        """    
        #当前位小于a[i] 的计算
        for j in range(0,digit):
            ans[i]+mi[i-1]
            
        """
        当前位小于a[i]的贡献,千位为2时候,当前为去0/1 低位可以是任意值
        mi[i-1]
        """
            
        #当前位等于a[i]的计算
        tmp -=digit*mi[i-1]
        ans[digit] +=tmp
        
        #减去前导为0的多余计算
        ans[0] -=mi[i-1]
        
    return ans 



#数位dp 的方式
"""从高位往低位递归枚举
dfs(pos,tight,leading_zero,cnt0-cnt9)


"""

from functools import lru_cache 

def count_digits_dp(n):
    # 将数字拆位
    digits = list(map(int,str(n)))
    
    @lru_cache(None)
    def dfs(pos,tight,leading_zero,cnt):
        if pos == len(digits):
            return cnt 
        
        up = digits[pos] if tight else 9  #确定当前位置可以填写最大数字       
        
        totle = [0]*10   #储存所有的结果
        
        #遍历当前位的所有可能取值
        for d in range(0,up+1):
            next_tight = tight and(d==up)
            next_leading_zero = leading_zero and(d==0)
            
            next_cnt = list(cnt)
            if not (next_leading_zero and d==0):
                next_cnt[d]+=1
            res = dfs(pos+1,next_tight,next_leading_zero,tuple(next_cnt))
            for i in range(10):
                totle[i] +=res[i]
        return totle
    
    
    
    
    


#状态压缩dp

#蒙德里安的梦想
"""求把N*M 的棋盘分割成1*2 的长方形,有多少方案？
比如,N = 2 ,M = 4 共有5种方案
输入有多组测试用例
每组测试用例中一行,包含两个整数N,M
当输入0,0 表示终止输入
每个测测试结果占用一行
"""

def mondriaan():
    while True:
        n,m = map(int,input().split())
        if n == 0 and m == 0:
            break 
        if n > m:
            n,m = m,n
    
        #合法状态与处理
        total_state = 1 << n  #n 列的棋盘一共有 2^n 种状态
        valid = [False] * total_state
        
        #两种状态相或不能又奇数个连续的0
        for s in range(total_state):
            cnt = 0  #统计当前连续的0的个数
            flag = True
            #遍历竖着的每一个格子
            for j in range(n):
                if s>> j & 1 :  #判断当前格子是否为1
                    if cnt & 1 :
                        flag = False
                        break  
                    cnt = 0  # 重置
                else:
                    cnt+=1
            #遍历完所有的格子，如果此时cnt 是奇数，仍然不合法
            if cnt &1: 
                flag = False
            valid[s] = flag
          
        #前面只是判断某一个状态是否合法，现在要判断两个状态是否能发生转移
        trans = [[] for _ in range(total_state)]
        for s1 in range(total_state):
            for s2 in range(total_state):
                if (s1&s2) == 0 and valid[s1|s2]:
                    trans[s1].append(s2)   #存放能够转移到s1的所有s2
                  
        #dp
        f = [[0]*total_state for _ in range(m+1)]  #初始化每一列
        f[0][0] = 1 #初始状态，没有任何的棋子，也即是合法的情况只有一种
        
        for i in range(1,m+1):
            for s in range(total_state):
                if valid[s]:
                    for s1 in trans[s]:
                        f[i][s] += f[i-1][s1]
                        
        print(f[m][0])
mondriaan()  

#DAG 上的dp
#最短hamilton 路径
"""
给定一张n个点的带权无向图,点从0-n-1 编号,求从0点到n-1点最短路径的长度
Hamilton 路径从0点到n-1 点不重不漏的恰好每个点经过一次
第一行输入整数n
接下来n行,其中第i 行第j个整数表示点i到点j的距离,记作(a[i,j])对于任意的i,j都保证有这个值
对于任意的x,y,z 数据保证a[x,x] = 0,a[x,y] = a[y,x],并且a[x,y]+a[y,z] >= a[x,z]

输出一个整数,表示hamilton 路径的长度
"""

#因为每个点都要经过,所以最短路无法解决

