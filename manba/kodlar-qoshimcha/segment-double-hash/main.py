# Kirish: satr va amallar; chiqish: palindrom javoblari.
# Vaqt O(n+q log(n+1)), xotira O(n). Kichik lotin alifbosi.
def solve(a):
    s = a[0]
    n = len(s)
    m1, m2, b = 1000000007, 1000000009, 911382323
    p1, p2 = [1]*(n+1), [1]*(n+1)
    for i in range(n):
        p1[i+1] = p1[i]*b % m1
        p2[i+1] = p2[i]*b % m2
    # Tugun: oldinga 2 hash, teskari 2 hash, uzunlik.
    # Birlashtirish O(1); uzunlik yordamida darajani moslaymiz.
    def merge(x, y):
        l, r = x[4], y[4]
        return ((x[0]*p1[r]+y[0])%m1, (x[1]*p2[r]+y[1])%m2,
                (y[2]*p1[l]+x[2])%m1, (y[3]*p2[l]+x[3])%m2, l+r)
    def leaf(c):
        v = ord(c)-96
        return (v,v,v,v,1)
    z = (0,0,0,0,0)
    size = 1
    while size < n:
        size *= 2
    tree = [z]*(2*size)
    for i,c in enumerate(s):
        tree[size+i] = leaf(c)
    for i in range(size-1,0,-1):
        tree[i] = merge(tree[2*i],tree[2*i+1])
    out = []
    for line in a[2:2+int(a[1])]:
        op,x,y = line.split()
        l = int(x)+size
        if op == '1':
            tree[l] = leaf(y)
            l //= 2
            while l:
                tree[l] = merge(tree[2*l],tree[2*l+1])
                l //= 2
        else:
            r = int(y)+size
            left = right = z
            while l < r:
                if l & 1:
                    left = merge(left,tree[l]); l += 1
                if r & 1:
                    r -= 1
                    # TUZOQ: o‘ng bo‘lakni oldinga qo‘shamiz.
                    right = merge(tree[r],right)
                l //= 2; r //= 2
            v = merge(left,right)
            out.append('YES' if v[:2] == v[2:4] else 'NO')
    return '\n'.join(out)

if __name__ == '__main__':
    import sys
    print(solve(sys.stdin.read().splitlines()))
