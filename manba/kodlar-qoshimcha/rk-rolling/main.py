# Rabin–Karp: bitta siljuvchi hash va aniq tasdiq
# Kirish/chiqish: s; p → moslik indekslari
# Murakkablik: O(n+m+hm) vaqt, O(k) natija xotirasi; h hash nomzodlari
import sys
def solve(a):
    s,p=a;n,m=len(s),len(p);M=1000000007;B=911382323
    if m>n:return ''
    power=pow(B,m-1,M); h=t=0
    for j in range(m):
        h=(h*B+ord(s[j]))%M;t=(t*B+ord(p[j]))%M
    ans=[]
    for i in range(n-m+1):
        if h==t and s.startswith(p,i):ans.append(str(i))
        # Chap harfning og‘irligini ayiramiz, so‘ng yangi harfni qo‘shamiz.
        if i+m<n:h=(((h-ord(s[i])*power)%M)*B+ord(s[i+m]))%M
    return ' '.join(ans)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
