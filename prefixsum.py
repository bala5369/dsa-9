'''prefix sum
            precomputing cumulating sums of data to answer range 
            sum queries work well effectively
            works from left to right
            t.c->O(n)
            s.c->O(1)
ex:
data=[2,4,,6,8,10]
index:0 1  2  3 4 
prefix sum:
 index     data      prefix
 0         2           2
 1         4           6
 2         6           12
 3         8           20
 4         10          30

 2 4 6 8 10                         
1->2  0  0  0  0 
2->2  6  0  0  0
3->2  6  12 0  0 
4->2  6  12 20 0
5->2  6  12 20 30'''

#code to perform prefix sum on the given user defined data and find the query range sum( like slicing or range is different)
'''n=int(input("enter the size of data:"))
arr=list(map(int,input("enter elements:").split()))
prefix=[0]*n
prefix[0]=arr[0]
for i in range(1,n):
    prefix[i]=prefix[i-1]+arr[i]
print("the prefix array data is:",prefix)
l=int(input("enter left index:"))
r=int(input("enter right index:"))
if l==0:
    print("sum is:",prefix[r])
else:
    print("sum:",prefix[r]-prefix[l-1])'''
#n queries
'''n=int(input("enter the size of data:"))
arr=list(map(int,input("enter elements:").split()))
prefix=[0]*n
prefix[0]=arr[0]
for i in range(1,n):
    prefix[i]=prefix[i-1]+arr[i]
print("the prefix array data is:",prefix)
q=int(input("enter number of queries:"))
for _ in range(q):
    l,r=map(int,input("enter right,left indexes:").split())
    if l==0:
        print("sum:",prefix[r])
    else:
        print("sum:",prefix[r]-prefix[l-1])'''


'''#1
for each query (l,r) count the array even numbers with prefix sum
    6
    5 2 8 1 3 7
    r1=0-5
    r2=1-3

#2
count number of subarrays equal to k
here sum must be equal to k
n=5
arr=1,2,3,2,1
k=3
o/p:2'''


#1
'''n=int(input("enter the size of data:"))
arr=list(map(int,input("enter elements:").split()))
prefix=[0]*n
prefix[0]=1 if arr[0]%2==0 else 0
for i in range(1,n):
    prefix[i]=prefix[i-1]+(1 if arr[i]%2==0 else 0)
print("the prefix array data is:",prefix)
q=int(input("enter number of queries:"))
for _ in range(q):
    l,r=map(int,input("enter right,left indexes:").split())
    if l==0:
        print(prefix[r])
    else:
        print(prefix[r]-prefix[l-1])'''

#2
'''n=int(input("enter the size of data:"))
arr=list(map(int,input("enter elements:").split()))
k=int(input("enter key value:"))
c=0
prefix=[0]*n
prefix[0]=arr[0]
for i in range(1,n):
    prefix[i]=prefix[i-1]+arr[i]
    if arr[i]+arr[i-1]==k:
        c+=1
print("the prefix array data is:",prefix)
print("the count is:",c)'''

n=int(input("enter the size of data:"))
arr=list(map(int,input("enter elements:").split()))
k=int(input("enter key value:"))
c=0
prefix=[0]*n
prefix[0]=(c:=c+1 if arr[0]+arr[1] else 0)
for i in range(1,n):
    prefix[i]=prefix[i-1]+(c:=c+1 if arr[i]+arr[i-1]==k else 0)
    #if arr[i]+arr[i-1]==k:
        #c+=1
print("the prefix array data is:",prefix)
print("the count is:",c)