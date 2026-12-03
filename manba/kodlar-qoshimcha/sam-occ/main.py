# Suffiks avtomat — qism satr chastotalari
# Kirish/chiqish: s; q; q bo‘sh bo‘lmagan a–z so‘rov → ustma-ust uchrashlar soni
# O(n+Q) vaqt, O(n) xotira (qat’iy alifbo, bucket tartib)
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
    s=a[0];go,length,link=sam(s)
    occ=[0]*len(go);v=0
    # Har prefiksning oxirgi pozitsiyasi aynan bitta holatga belgilanadi.
    for c in s:
        v=go[v][c];occ[v]+=1
    buckets=[[] for _ in range(len(s)+1)]
    for v,k in enumerate(length): buckets[k].append(v)
    for bucket in reversed(buckets[1:]):
        for v in bucket: occ[link[v]]+=occ[v]
    out=[]
    for p in a[2:2+int(a[1])]:
        v=0
        for c in p:
            if c not in go[v]: v=-1;break
            v=go[v][c]
        out.append(str(occ[v] if v>=0 else 0))
    return '\n'.join(out)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
