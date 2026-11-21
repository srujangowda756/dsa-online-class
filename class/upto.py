a=[4,3,2,6,7,1,1,5,8]
for i in range(1,len(a)):
    j=i            
    
    while j>=0 and a[j]<a[j-1]:
        a[j],a[j-1]=a[j-1],a[j]
        j-=1

print(a)                 


a=[4,3,2,6,7,1,1,5,8]
for i in range(len(a)):
    mini = i
    for j in range(i+1,len(a)):
        if a[j]<a[mini]:
           mini = j
    a[i],a[mini]=a[mini],a[i]
print(a)
       
    
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        d1={}
        d2={}
        for i in range(len(s)):
            d1[s[i]]=d1.get(s[i],0)+1
            d2[t[i]]=d2.get(t[i],0)+1
        return d1==d2
        

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        d1={}
        d2={}
        for i in range(len(s)):
            if s[i] not in d1:
                d1[s[i]]=0
            d1[s[i]]=d1[s[i]]+1
            if t[i] not in d2:
                d2[t[i]]=0
            d2[t[i]]=d2[t[i]]+1
        return d1==d2
        

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        cont=set()
        for i in nums:
            if i in cont:
                return True
            cont.add(i)
        return False       


from collections import deque

def bfs(graph, start):
    queue = deque([start])
    visited = set([start])

    while queue:
        node = queue.popleft()
        print(node)

        for i in graph[node]:
            if i not in visited:
                visited.add(i)
                queue.append(i)


graph = {
    'A': ['B', 'D', 'F'],
    'B': ['G', 'C', 'A'],
    'D': ['E', 'A'],
    'F': ['A'],
    'G': ['D'],
    'C': ['B'],
    'E': ['D']
}

start = 'A'
bfs(graph, start)


grapgh={
A:[B,D,F],
B:[G,C,A],
D:[E,A]
F:[A]
G:[D]
C:[B]
E:[D]
}
start='A'
visted=set([start])

def dfs(grapgh,start,visted)
    for i in graph[start]:
        if i not in visted:
            visted.add(i)
            dfs(graph,i,visted)
dfs(grapgh,start,visted)


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen=set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        return False
        

        