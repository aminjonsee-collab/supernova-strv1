# KMP qidiruvi
# Kirish/chiqish: matn; namuna (bo‘sh emas) → moslik indekslari
# Murakkablik: O(n+m) vaqt, O(m+k) xotira
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

def prefix(s):
    # pi[i] — s[:i+1] ning eng uzun xos chegara uzunligi. O(n).
    pi=[0]*len(s)
    for i in range(1,len(s)):
        j=pi[i-1]
        while j>0 and s[i]!=s[j]:
            j=pi[j-1]  # Oldingi chegaraning chegarasiga qaytamiz.
        if s[i]==s[j]: j+=1
        pi[i]=j
    return pi

def solve(a):
    s,p=a; pi=prefix(p); j=0; ans=[]
    for i,c in enumerate(s):
        while j>0 and c!=p[j]: j=pi[j-1]
        if c==p[j]: j+=1
        if j==len(p):
            ans.append(str(i-j+1))
            # TUZOQ: ustma-ust mosliklar uchun j ni nolga emas chegaraga qaytaramiz.
            j=pi[j-1]
    return ' '.join(ans)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
