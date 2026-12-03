# Suffiks avtomat — k-chi turli qism satr
# Kirish/chiqish: s; k (1 ≤ k ≤ 10^18) → leksikografik k-chi bo‘sh bo‘lmagan turli qism satr, mavjud bo‘lmasa NONE
# O(26n) vaqt, O(n) xotira (qat’iy alifbo)
import sys
from collections import deque

def sam(s):
    # len: maksimal uzunlik; link: eng uzun boshqa endpos sinfi. O(n) (alifbo qat’iy).
    go=[{}]; length=[0]; link=[-1]; last=0
    for c in s:
        cur=len(go);go.append({});length.append(length[last]+1);link.append(0);p=last
        while p>=0 and c not in go[p]: go[p][c]=cur;p=link[p]
        if p>=0:
            q=go[p][c]
            if length[p]+1==length[q]: link[cur]=q
            else:
                # Klon eski o‘tishlarni saqlaydi, lekin maksimal uzunligi qisqaroq.
                clone=len(go);go.append(go[q].copy());length.append(length[p]+1);link.append(link[q])
                while p>=0 and go[p].get(c)==q: go[p][c]=clone;p=link[p]
                link[q]=link[cur]=clone
        last=cur
    return go,length,link

# Kirish: stdin qatorlari; chiqish: javob satri. Murakkablik yuqorida.
def solve(a):
    s=a[0];k=int(a[1]);go,length,link=sam(s)
    buckets=[[] for _ in range(len(s)+1)]
    for v,x in enumerate(length): buckets[x].append(v)
    dp=[0]*len(go)
    for bucket in reversed(buckets):
        for v in bucket: dp[v]=sum(1+dp[u] for u in go[v].values())
    if k<1 or k>dp[0]: return 'NONE'
    v=0;ans=[]
    while k:
        for c,u in sorted(go[v].items()):
            block=1+dp[u]
            if k>block: k-=block;continue
            ans.append(c);v=u;k-=1;break
    return ''.join(ans)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
