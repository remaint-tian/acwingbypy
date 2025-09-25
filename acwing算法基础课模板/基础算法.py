#快速排序
def quick_sort(arr, l, r):
    pivot = arr[l]
    i,j = l-1,r+1  
    """
    这里指针指向两侧偏移一个位置的原因
    后续当交换元素时候将 i,j 移动到下一个位置
    whatever 先将i ,j 移动到下一个位置再去判断。
    因此这里需要提前偏移
    """
    if l >= r: return
    while True:
        
        while True :
            i+=1
            if arr[i] > pivot:break 
            
        while True:
            j-=1
            if arr[j] < pivot:break
            
        if i >= j: break
         #外层循环当i>=j时候退出
        arr[i],arr[j] = arr[j],arr[i]
        
    """
    分成这样的三个区域 
    [l ... j] [pivot] [j+1 ... r]
    基准值用的是最左边的值arr[l]  
    j 往右移动，最后停在了一个< pivoit 的位置 
    这保证了j位置的元素一定是小于等于pivot的
    """

    quick_sort(arr,l,j)  
    quick_sort(arr,j+1,r)
    return arr
            
    
arr = list(map(int,input().split()))
quick_sort(arr,0,len(arr)-1)
print(arr)
    
    

#归并排序 
def merge_sort(arr,l,r):
    res = []
    if l>=r:
        return
    mid = (l+r)//2
    merge_sort(arr,l,mid)
    merge_sort(arr,mid+1,r)
    i,j = l,mid+1
    while i<=mid and j<=r:  #因为是先添加元素再移动指针，所以这里是<=，结束条件是一方到达终点（终点出也要判断）
        if arr[i] <= arr[j]:
            res.append(arr[i])
            i+=1      #这里要先添加元素，再移动指针
        else:
            res.append(arr[j])
            j+=1
            
    if i <= mid:
        res.extend(arr[i:mid+1])
    if j <= r:
        res.extend(arr[j:r+1])
    arr = [x for x in res]
    return arr

arr  = list(map(int,input().split()))
print(merge_sort(arr,0,len(arr)-1))

#第k小数
"""给定无序数组,找到第k小的数"""
#找第k小
def find_kth_smaller(arr,l,r,k):
    pivot = arr[l]
    i,j = l-1,r+1
    if l > r:
        return
    while True:
        while True:
            i+=1
            if arr[i] >= pivot:break
        while True:
            j-=1
            if arr[j] <=pivot:break
        if i >=j :break
        arr[i],arr[j] = arr[j],arr[i]
    if j-l+1 >=k:
        return find_kth_smaller(arr,l,j,k)
    else:
        return find_kth_smaller(arr,j+1,r,k-(j-l+1))
    

#二分查找
"""给定一个按照升序排列的长度为n的整数数组,以及q个查询。
对于每个查询,返回一个元素k的起始位置和终止位置(位置从0开始)
如果不存在，返回[-1,-1]
"""
def binary_search_first_and_last(arr, x):
    n = len(arr)

    # 查找第一个位置
    l, r = 0, n - 1
    while l < r:
        mid = (l + r) // 2
        if arr[mid] >= x:
            r = mid
        else:
            l = mid + 1

    # 检查第一个位置是否存在
    if arr[l] != x:
        print("-1 -1")
        return

    # 第一个x的位置
    first = l

    # 查找最后一个位置
    l, r = 0, n - 1
    while l < r:
        mid = (l + r + 1) // 2  # 注意这里+1，向上取中点
        if arr[mid] <= x:
            l = mid
        else:
            r = mid - 1

    # 最后一个x的位置
    last = l

    print(first, last)


# 示例数据读取
n, m = map(int, input().split())
q = list(map(int, input().split()))

for _ in range(m):
    x = int(input())
    binary_search_first_and_last(q, x)




#前缀和（主前缀和函数+区间和（子矩阵））
"""输入一个长度为n的整数序列,接下来输入m个询问
每个询问输入一堆l,r
对于每个询问,输出原序列中从第l个数到第r个数的和
"""

def pre_sum_query(arr):
    #计算前缀和
    """
    Python 中数组下标从0开始
    b[i] = b[i-1]+a[i-1]
    """
    n = len(arr)
    prefix_sum =[0]*(n+1)
    for i in range(1,n+1):
        prefix_sum[i] = prefix_sum[i-1]+arr[i-1]                
    return prefix_sum

#用于求区间和
def  prefix_sum(prefix_sum,l,r):
    return prefix_sum[r]-prefix_sum[l-1]


n,m = map(int,input().split())    #解包
arr = list(map(int,input().split()))

prefix_sum = pre_sum_query(arr)

for _ in range(m):
    l,r = map(int,input().split())
    print(prefix_sum(prefix_sum,l,r))



    
#二维前缀和
"""输入一个n行m列的整数矩阵,再输入q个询问,每个询问包含四个整数x1,y1,x2,y2
表示一个子矩阵的左上角坐标和右下角坐标"""
def pre_prefix_sum(arr):
    n,m = len(arr),len(arr[0])
    prefix_num = [[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,m+1):
            prefix_num[i][j] = prefix_num[j-1][i]+prefix_num[i][j-1]-prefix_num[i-1][j-1]+arr[i-1][j-1]
    return prefix_num 
    
#用于求子矩阵的函数
def query_prefix(prefix_num,x1,y1,x2,y2):
    return prefix_num[x2][y2]-prefix_num[x2][y1-1]-prefix_num[x1-1][y2]+prefix_num[x1-1][y1-1]

n,m,p = map(int,input().split())
arr = [[int(x) for x in input().split()] for _ in range(n)]

prefix = pre_prefix_sum(arr)
for _ in range(p):
    x1,y1,x2,y2 = map(int,input().split())
    print(query_prefix(prefix,x1,y1,x2,y2)) 
    
     
#一维差分
"""输入一个长度为n的整数序列
接下来输入m个操作,每个操作包含三个整数l,r,c
表示将序列中[l,r]之间的每个数加c
输出最终序列
第一行包含两个整数n和m
第二行包含n个整数,表示整数序列
接下来m行,每行包含三个整数l,r,c"""


def apply_range_add(n,nums,operations):
    
    diff = [0]*(n+2)
    
    for l,r,c in operations:
        diff[l]+=c
        diff[r+1]-=c
        
    for i in range(1,n+1):
        diff[i]+=diff[i-1]   #将差分数组转换为前缀和数组
        nums[i-1]+=diff[i]  #将累计增量应用到原数组中
    return nums 


n,m = map(int,input().split())
nums = list(map(int,input().split()))
operations = [tuple(map(int,input().split())) for _ in range(m)]
result = apply_range_add(n,nums,operations)  #返回结果
print(" ".join(map(str,result)))  #输出结果
  
#二维差分 
"""输入一个n行m列的整数矩阵
接下来输入p个操作,每个操作包含五个整数x1,y1,x2,y2,c
表示将以(x1,y1)为左上角,(x2,y2)为右下角的子矩阵中的每个元素加c
输出执行完所有操作后的矩阵
第一行包含三个整数n,m,p
接下来n行,每行包含m个整数,表示整数矩阵
接下来p行,每行包含五个整数x1,y1,x2,y2,c
"""
def apply_range_add_2d(n, m, grid, operations):

    # 构建二维差分数组
    diff = [[0] * (m + 2) for _ in range(n + 2)]

    # 记录每个操作对差分数组的贡献
    for x1, y1, x2, y2, c in operations:
        diff[x1][y1] += c
        diff[x2 + 1][y1] -= c
        diff[x1][y2 + 1] -= c
        diff[x2 + 1][y2 + 1] += c

    # 通过二维差分还原整个矩阵
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            diff[i][j] += diff[i - 1][j] + diff[i][j - 1] - diff[i - 1][j - 1]
            grid[i - 1][j - 1] += diff[i][j]  # grid是0-based

    return grid


n, m, p = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]
operations = [tuple(map(int, input().split())) for _ in range(p)]

result = apply_range_add_2d(n, m, grid, operations)
for row in result:
    print(" ".join(map(str, row)))




#双指针
"""输入一个字符串，每个单词由空格隔开，将每个单词输出"""
def print_words(string):
    n = len(string)
    """第一个指针指向每个单词的第一个字母
    第二个指针指向每个单词的最后一个字母"""
    i = 0
    while i < n:
        #每次处理新单词的时候，必须从当前的i 开始
        j = i 
        while j < n and string[j] != " ":
            j += 1
        print(string[i:j])
        i = j+1
        
    return 0
string = input()
print_words(string)


#z最长连续不重复子序列
"""给出一个长度为n 的整数序列,请找出最长的不包含重复数字的连续子序列,输出它的长度
第一行为n 第二行为这个整数序列
"""
def longest_subsequence(nums):
    n = len(nums)
    i,j = 0,0
    res = 0
    """对于检查窗口是否有重复元素
    通常用哈希表来表示"""
    hashmap = {}
    for i in range(n):
        if nums[i] in hashmap  and j<=i :
            j = hashmap[nums[i]]+1   #将j指针移动到重复元素的下一个位置  
        hashmap[nums[i]] = i         #将不重复的元素加入哈希表，值为下标
        res = max(res,i-j+1)   
        
    return res 
    
#最长子数组的和不超过k
def max_length_k(nums,k):
    i,j= 0,0
    n = len(nums)
    sum_k = 0
    max_length = 0
    for i in range(n):
        sum_k+=nums[i]
        while j <= i and sum_k > k:
            sum_k -= nums[j]
            j+=1
        max_length = max(max_length,i-j+1)  #满足条件后更新
    return max_length
nums = [1,2,3,4,5,6,7,8,9,10]
k = 15
            
#寻找最短的和大于k 的子数组       
def shortest_subarray_sum_at_least_k(arr, k):
    left, sum_ = 0, 0
    min_length = float('inf')

    for right in range(len(arr)):
        sum_ += arr[right]  # ✅ 扩展窗口
        
        while sum_ >= k:  # ✅ 窗口满足条件，开始收缩
            min_length = min(min_length, right - left + 1)
            sum_ -= arr[left]
            left += 1


    return min_length if min_length != float('inf') else 0



#位运算
"""给定一个长度为n的数列,求二进制表示中1的个数
第一行包含整数n ,第二行包含n个整数,表示整个数列"""
def lowbit(x):
    return x&-x
def count_ones(nums):
    ans = []
    for num in nums:
        count = 0
        while num:
            num -= lowbit(num) #num 每次都减去最后一个1
            count+=1
        ans.append(count)
    return ans
n = int(input())
nums = list(map(int,input().split()))
print(" ".join(map(str,count_ones(nums)))) 




#离散化（映射）
"""假设有一个无限长的数轴,数轴上每个数都是0
现在我们进行n次操作,每次操作将莫伊位置x上的数加c
接下来,进行m次询问,每次询问包含两个整数l,r,求区间[l,r]中所有数的和  ——> 差分+前缀和？
第一行包含两个整数n,m
接下来n行,每行包含两个整数x,c
接下来m行,每行包含两个整数l,r

输出： 输出m个整数,表示每个询问的答案
""" 
import bisect
n, m = map(int, input().split())
# 统计每个位置的总增加值
d = {}
for _ in range(n):
    x, c = map(int, input().split())
    if x not in d:
        d[x] = c
    else:
        d[x] += c

# 离散化：去重并排序
alls = sorted(d.keys())

# 构建前缀和数组
pre_sum = [0] * (len(alls) + 1)
for i in range(len(alls)):
    pre_sum[i+1] = pre_sum[i] + d[alls[i]]

# 处理每个查询
for _ in range(m):
    l, r = map(int, input().split())
    # 找到左边界（第一个 >= l 的位置）
    left = bisect.bisect_left(alls, l)
    # 找到右边界（最后一个 <= r 的位置）
    right = bisect.bisect_right(alls, r) - 1
    if left > right:
        print(0)
    else:
        print(pre_sum[right + 1] - pre_sum[left])


#区间合并（贪心） 按照左端点排序，然后合并重叠区间
"""给定n个区间[li,ri] 要求合并所有有交集的区间
如果在端点相交,也算有交集,输出合并完成之后的区间个数"""
def merge_intervals(intervals):
    if not intervals:
        return 0
    intervals.sort(key = lambda x : x[0] )  #X代表每一个元素 ： X[0] 取左端点为排序依据
    count = 0
    st,en = intervals[0]
    for s,e in intervals[1:]:
        if s<= en:
            en = max(en,e)
        else:
            count +=1
            st,en = s,e
    return count+1   #最后一个区间没有被统计
a = int(input())
n = [tuple(map(int,input().split())) for _ in range(a)]
print(merge_intervals(n))

