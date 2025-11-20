n=int(input())
Arr=list(map(int,input().split()))
even=0
odd=0
for i in range(len(Arr)):
    if(n%2 ==0):
        even = even+1
                
    else:
        odd = odd+1
print(even)
print(odd)