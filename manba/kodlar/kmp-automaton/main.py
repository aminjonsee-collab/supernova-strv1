# KMP avtomati
# Kirish/chiqish: matn; namuna (bo‘sh emas) → moslik indekslari
# Murakkablik: O(26m+n) vaqt, O(26m+k) xotira
# Qabul holati uchun ham o‘tishlar quriladi; shunda ustma-ust mosliklar saqlanadi.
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
    s,p=a; m=len(p); pi=prefix(p); go=[[0]*26 for _ in range(m+1)]
    for j in range(m+1):
        for c in range(26):
            if j<m and ord(p[j])-97==c: go[j][c]=j+1
            elif j: go[j][c]=go[pi[j-1]][c]
    j=0; ans=[]
    for i,c in enumerate(s):
        j=go[j][ord(c)-97]
        if j==m: ans.append(str(i-m+1))
    return ' '.join(ans)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
