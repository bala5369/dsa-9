#optimization=>O-code efficient,less memeory        
#O-time,space
'''time complexity growth order
example:                        constant            complexity
1)accessing an element         constant               O(1)
exp:[1,2,3,4,7,8]               
2).searching(binary)            logarithmic             O(log n)
exp:[1,3,2,5,4,7,8]             d=left right
3)looping                       linear access             O(N)
exp:[1,2,3,4,5,6,7]
4)nested loop                   quadaratic               O(n^2)
exp:for i n range(n):
            for j in range(n):
5)sort quick sort/merge sort     log-linear            O(nlog(n)
6)recursion                      exponenetial          O(@**n)
7)edge cases                     summation             O(n+k)
8)repeated values                hashini
9)next greater /smaller          monotonic
10)range of                      prefix sum
for i in range(n):->O(n)
    for i in range(n):
        for j in range(n)->O(n^2)
#logging-here 4 is polymorphed as 2
n=5
while n>1:
    n=n//2'''


#two sum with 2 pointer technique
#bruteforce->O(n^3)
'''arr=list(map(int,input("enter values:").split()))
target=int(input("enter target:"))
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i]+arr[j]==target:
            print("indexes are:",i,j)
            break'''
#hashini->O(n)
'''arr=list(map(int,input("enter values:").split()))
target=int(input("enter target:"))
seen={}
for i in range(len(arr)):
    x=target-arr[i]
    if x in seen:
        print(seen[x],i)
        break
    seen[arr[i]]=i'''

