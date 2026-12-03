# LCS uzunligi — bir qatorli DP
# Kirish/chiqish: ikki kichik lotin satri → LCS uzunligi
# O(nm+n+m) vaqt, O(min(n,m)) yordamchi xotira
# Ikki satrni oladi, optimal umumiy ketma-ketlik uzunligini qaytaradi.
def solve(a):
    s,t=a
    if len(t)>len(s):
        s,t=t,s  # Qatorni qisqa satrga moslaymiz.
    d=[0]*(len(t)+1)
    for c in s:
        diag=0
        for j,x in enumerate(t,1):
            top=d[j]  # TUZOQ: ustidagi eski qiymatni yozishdan oldin saqlash.
            d[j]=diag+1 if c==x else max(top,d[j-1])
            diag=top  # Keyingi katakning eski diagonali.
    return str(d[-1])

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read().splitlines()))
