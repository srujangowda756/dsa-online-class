#insertion sort
a=[4,3,2,6,7,1,1,5,8]
for i in range(1,len(a)):
    j=i            
    
    while j>=0 and a[j]<a[j-1]:
        a[j],a[j-1]=a[j-1],a[j]
        j-=1

print(a)                 

#selection sort
a=[4,3,2,6,7,1,1,5,8]
for i in range(len(a)):
    mini = i
    for j in range(i+1,len(a)):
        if a[j]<a[mini]:
           mini = j
    a[i],a[mini]=a[mini],a[i]
print(a)

class Solution:
    def isHappy(self, n: int) -> bool:
        if n==1 or n==7:
            return True
        
        if n<10:
            return False
        
        tot = 0
        while n:
            temp = n%10
            tot+=temp*temp
            n=n//10
        return self.isHappy(tot)