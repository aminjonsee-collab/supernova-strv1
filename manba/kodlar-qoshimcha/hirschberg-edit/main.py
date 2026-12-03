# Hirschberg — Levenshtein tekislashini tiklash
# Kirish/chiqish: ikki a–z satri → masofa; keyingi ikki qator tekislangan satrlar (- bo‘shliq)
# O(nm+n+m) vaqt, O(m+log(n+1)) ishchi xotira, O(n+m) chiqish; m ikkinchi satr uzunligi
# Satrlarning interval DP qatori; reverse ikkala intervalni teskari o‘qiydi.
# O((r-l)*(v-u)+v-u) vaqt, O(v-u+1) xotira.
def row(s,t,l,r,u,v,reverse):
    m=v-u
    d=list(range(m+1))
    for i in range(r-l):
        c=s[r-1-i] if reverse else s[l+i]
        e=[i+1]+[0]*m
        for j in range(1,m+1):
            x=t[v-j] if reverse else t[u+j-1]
            e[j]=min(d[j]+1,e[j-1]+1,d[j-1]+(c!=x))
        d=e
    return d

# Optimal tekislashning o‘rta qatorini topish; ikki qator rekursiyadan oldin bo‘shaydi.
def split(s,t,l,mid,r,u,v):
    f=row(s,t,l,mid,u,v,False)
    b=row(s,t,mid,r,u,v,True)
    m=v-u
    return u+min(range(m+1),key=lambda j:f[j]+b[m-j])

# [l,r), [u,v) interval uchun optimal tekislashni natijaga qo‘shadi.
# TUZOQ: kesilgan satr nusxalarini rekursiyada saqlamaymiz.
def align(s,t,l,r,u,v,x,y):
    n,m=r-l,v-u
    if n==0:
        for j in range(u,v):
            x.append('-');y.append(t[j])
        return
    if m==0:
        for i in range(l,r):
            x.append(s[i]);y.append('-')
        return
    if n==1 or m==1:
        # Bir belgini mos kelsa aynan mos joyga, aks holda birinchi joyga tekislaymiz.
        if n==1:
            j=t.find(s[l],u,v)
            if j<0:j=u
            for k in range(u,v):
                x.append(s[l] if k==j else '-');y.append(t[k])
        else:
            i=s.find(t[u],l,r)
            if i<0:i=l
            for k in range(l,r):
                x.append(s[k]);y.append(t[u] if k==i else '-')
        return
    mid=(l+r)//2
    k=split(s,t,l,mid,r,u,v)
    align(s,t,l,mid,u,k,x,y)
    align(s,t,mid,r,k,v,x,y)

# Kirish: ikki satr. Chiqish: optimal narx va ikkita tekislangan qator.
def solve(a):
    s,t=a;x=[];y=[]
    align(s,t,0,len(s),0,len(t),x,y)
    return str(sum(c!=d for c,d in zip(x,y)))+'\n'+''.join(x)+'\n'+''.join(y)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read().splitlines()))
