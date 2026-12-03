# Qism ketma-ketlik so‘rovlari — pozitsiyalar va ikkilik qidiruv
# Kirish/chiqish: s; q; q namuna → YES/NO (har biri alohida qator)
# O(n+L log(n+1)+q) vaqt, O(n+26) indeks xotirasi; L barcha namunalar uzunligi
from bisect import bisect_left
# Har harf uchun saralangan indekslar; har so‘rovda eng erta mumkin bo‘lgan indeks.
def solve(a):
    s=a[0];positions=[[] for _ in range(26)]
    for i,c in enumerate(s):positions[ord(c)-97].append(i)
    out=[]
    for p in a[2:2+int(a[1])]:
        v=0;ok=True
        for c in p:
            arr=positions[ord(c)-97]
            j=bisect_left(arr,v)
            if j==len(arr):ok=False;break
            v=arr[j]+1  # Keyingi belgi shu indeksdan qat’iy keyin bo‘lishi kerak.
        out.append('YES' if ok else 'NO')
    return '\n'.join(out)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read().splitlines()))
