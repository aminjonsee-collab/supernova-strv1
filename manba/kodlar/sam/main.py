# Suffiks avtomat qurish: turli qism satrlar
# Kirish/chiqish: 1 satr → turli bo‘sh bo‘lmagan qism satrlar soni
# Murakkablik: O(n) vaqt, O(n) xotira (qat’iy alifbo)
# 
import sys
from collections import deque, Counter
from bisect import bisect_left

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

def solve(a):
    go,length,link=sam(a[0])
    # Har holat len(link)+1 .. len oralig‘idagi qism satrlarni ifodalaydi.
    return str(sum(length[v]-length[link[v]] for v in range(1,len(go))))

if __name__ == "__main__":
    # Qatorlarni o‘qib, natijani chiqaramiz; bo‘sh satr ham saqlanadi.
    print(solve(sys.stdin.read().splitlines()))
