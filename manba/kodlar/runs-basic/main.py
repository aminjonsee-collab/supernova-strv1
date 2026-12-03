# Davrlar va takrorlanishlar: kvadrat qism satrlar
# Kirish/chiqish: 1 satr → xx shaklidagi qism satrlar soni (pozitsiya va uzunlik bilan)
# Murakkablik: O(n²) vaqt, O(n) yordamchi xotira
# Bu runs yoki Main–Lorentz implementatsiyasi emas; takrorlanish uchun tayanch algoritm.
import sys
from collections import deque, Counter
from bisect import bisect_left

def zfunc(s):
    # [l,r) — hozirgacha topilgan o‘ngdagi eng uzoq mos oyna. O(n).
    z=[0]*len(s); l=r=0
    for i in range(1,len(s)):
        if i<r: z[i]=min(r-i,z[i-l])
        while i+z[i]<len(s) and s[z[i]]==s[i+z[i]]: z[i]+=1
        if i+z[i]>r: l,r=i,i+z[i]
    return z

def solve(a):
    s=a[0];ans=0
    for i in range(len(s)):
        z=zfunc(s[i:])
        for k in range(1,len(z)//2+1):
            if z[k]>=k:ans+=1
    return str(ans)

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
