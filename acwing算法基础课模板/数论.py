#埃氏筛法求质数
"""给定一个正整数n求出1——n 中的所有质数的个数"""
def find_prime(n):
    is_prime = [True]*(n+1)
    is_prime[0]=is_prime[1]=False
    
    for i in range(2,int(n**0.5)+1):
        if is_prime[i]:
            for j in range(i*i,n+1,i):
                is_prime[j] = False
    return [i for i in range(2,n+1) if is_prime[i]]

#线性筛质数（空列表中添加质数）
def liner_prime(n):
    is_prime = [True]*(n+1)
    prime = []
    for i in range(2,n+1):
        if is_prime[i]:
            prime.append(i)
        for p in prime:
            if i*p > n :
                break
            is_prime[i*p] = False
            if i%p == 0:
                """
                i%p == 0
                意味着i 之前被p 筛选过了
                由于p在列表中是由小到大排列的,此时i的最小质因子就是p,
                i 乘以其他列表中的指数也一定会被p给筛掉
                比如 4 %2 ==0 , [2,3]就不需要将p循环到3 再去筛选12 了直接break                 
                """
                break
            
    return prime

#试除法求约数
"""给定n个正整数ai,对于每个ai 求出他的所有约数"""
def find_divisions(n):
    small_divisions = []
    big_divisions = []
    for i in range(1,int(n**0.5)+1):
        if n%i == 0:
            small_divisions.append(i)
            if i!= n//i :
                big_divisions.append(n//i)
    return small_divisions + big_divisions[::-1]

def print_number(numbers):
    for number in numbers:
        divisions = find_divisions(number)
        print(str(divisions))

if __name__ == "__main__":
    numbers = list(map(int, input().split()))
    print_number(numbers)

    
#求约数的个数
"""给定n个正整数ai ,求出这些数的乘积的约数的个数"""
#正整数质因子分解，并将其储存在字典中

def prime_factors(n):
    factor = {}
    if n == 1: return factor
    while n%2 == 0:
        if 2 not in factor :
            factor[2] = 0
        factor[2] += 1
        n//=2
    #偶数处理完之后，仅仅剩余奇数。
    p = 3 
    while p*p <= n:
        while n%p == 0:
            if p not in factor:
                factor[p] = 0
            factor[p] += 1
            n//=p
        p+=2 
    #当不符合循环条件（即为 p*p >n，且当前n 大于1），此时的n也是质数
    if n > 1:
        factor[n] = 1
       
    return factor
 
#统计最终的指数（同样用哈希表）    
def count_divisiors(numbers):
    prime_count = {}
    
    for num in numbers :
        factors = prime_factors(num)
        for key,value in factors.items():
            if key not in prime_count:
                prime_count[key] = 0
            prime_count[key] += value 
            
    n = 1
    for value in prime_count.values():
        n *= (value + 1)
    return n%(10**9+7)

if __name__ == "__main__":
    numbers = []
    while True:
        try:
            number = int(input())
            numbers.append(number)
        except ValueError:
            break
    print(count_divisiors(numbers))
    
    
    
#求约数的和
    
"""给出n个正整数ai,求出这些数的乘积的约数的和"""

#正整数质因子分解，并将其储存在字典中

def prime_factors(n):
    factor = {}
    if n == 1: return factor
    while n%2 == 0:
        if 2 not in factor :
            factor[2] = 0
        factor[2] += 1
        n//=2
    #偶数处理完之后，仅仅剩余奇数。
    p = 3 
    while p*p <= n:
        while n%p == 0:
            if p not in factor:
                factor[p] = 0
            factor[p] += 1
            n//=p
        p+=2 
    #当不符合循环条件（即为 p*p >n，且当前n 大于1），此时的n也是质数
    if n > 1:
        factor[n] = 1
       
    return factor

def geometric_sequence(p,e):
    return (p**(e+1)-1)/(p-1)

def count_divisiors(numbers):
    # 统计每个数的因子个数
    divisiors = {}
    for num in numbers:
        factors = prime_factors(num)
        for key,value in factors.items():
            if key not in divisiors:
                divisiors[key] = 0
            divisiors[key] += value
            
    s = 1        
    for key,value in divisiors.items():
        s*=geometric_sequence(key,value)
    return s%(10**9+7) 

if __name__ == "__main__":
    numbers = []
    while True:
        try:
            number = int(input())
            numbers.append(number)
        except ValueError:
            break
    print(count_divisiors(numbers))
    
    
    
#欧拉函数
"""求正整数n的欧拉函数的值"""
def euler_function(n):
    ans = n
    for i in range(2,int(n**0.5)+1):
        if n%i == 0:
            ans *= (1 - 1/i)
            while n%i == 0:
                n//=i
    if n > 1:
        ans *= (1 - 1/n)
    return int(ans)
def every_euler_function(numbers):
    for number in numbers:
        print(euler_function(number))
        
    
if __name__ == "__main__":
    numbers = []
    while True:
        try:
            line = input().strip()  # 去除首尾空白字符
            if not line:  # 如果是空行就退出
                break
            number = int(input())
            numbers.append(number)
        except ValueError:
            break
    every_euler_function(numbers)
    
    
#筛法求多个数的欧拉函数
"""给一个正整数N ,求出1-N 中每个数的欧拉函数之和"""
def linear_euler_function(n):
    #储存初始的欧拉函数值
    phi = list(range(n+1))       
    is_prime = [True]*(n+1)
    prime = []
    
    for i in range(2,n+1):
        if is_prime[i]:
            prime.append(i)
            phi[i] = i-1 
        for p in prime:
            if i*p > n :
                break 
            is_prime[i*p] = False
            if i%p==0:
                phi[i*p] = phi[i]*p 
                
                break #不需要在检查其他的p
            else:
                phi[i*p] = phi[i]*(p-1)
    return sum(phi)

#快速幂


#递归版本的快速幂 求解a^b
def binpow(a, b):
    if b == 0:
        return 1
    res = binpow(a, b//2)
    if b % 2 == 0:
        return (res * res) 
    else:
        return (res * res * a)
#迭代版本的快速幂 
# b & 1 检查当前位是否为1
# b >>= 1 将b右移一位，相当于b = b // 2
def binpow(a,b):
    res =1
    while b >0 :
        if b & 1:
            res = res*a 
        a= a*a
        b>>=1
    return res

#模意义下取幂——> 将每个值都进行取模运算
"""计算x^n mod m"""

def binpow(a,b,m):
    res = 1
    a%=m   #确保初始值在合理范围中
    while b > 0:
        if b&1:
            res = res*a%m   #防止中间结果溢出
        a = a*a%m
        b>>=1
    return res
def binpow(a, b, p):
    if b == 0:
        return 1
    res = binpow(a, b//2, p)
    if b % 2 == 0:
        return (res * res) % p
    else:
        return (res * res * a) % p

 

#快速幂求逆元
"""给出N组ai pi, 其中pi 是质数（要用到费马定理） 求ai 模pi 的逆元"""
def binpow(a,b,p):
    res = 1
    a%=p   #确保初始值在合理范围中
    while b > 0:
        if b&1:
            res = res*a%p   #防止中间结果溢出
        a = a*a%p
        b>>=1
    return res
def binpow(a, b, p):
    if b == 0:
        return 1
    res = binpow(a, b//2, p)
    if b % 2 == 0:
        return (res * res) % p
    else:
        return (res * res * a) % p
     
     
def inverse_mod(numbers):
    for number in numbers :
        a,p = number[0],number[1]
        if number[0]%number[1]!=0:   # p=2 的时候应该也为 impossible
            print(binpow(a,p-2,p))
            
        else:
            print("impossible")
            
if __name__ == "__main__":
    numbers = []
    while True:
        try:
            """
            使用strip去除首尾空白字符
            检查是否有空白行
            检查是否有两个数字
            将字符串转换为数字
            line = input().strip()
            if not line :
                break 
            a , p = map(int,line.aplit())
            numbers.append([a,p])
            """
            line = input().strip()
            if not line :
                break #如果是空行就退出          
            number = line.split()
            number.append([int(number[0]),int(number[1])])              
        except ValueError:
            break
    inverse_mod(numbers)
    
    
#拓展欧几里得算法
"""给出n组正整数ai bi,求出每组ai bi对应的xi , yi 使得ai*xi + bi*yi = gcd(ai,bi)"""
def extend_gcd(a,b):
    if b== 0:
        return a,1,0    # 当在python 中用逗号分隔多个值的时候，python 会自动将之打包成一个元组
    gcd,x1,y1 = extend_gcd(b,a%b)
    x = y1
    y = x1- (a//b)*y1 
    return gcd,x,y




        


    