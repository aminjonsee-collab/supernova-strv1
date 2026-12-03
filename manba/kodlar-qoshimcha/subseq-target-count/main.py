# Berilgan namunani qism ketma-ketlik sifatida sanash
# Kirish/chiqish: s; t → t ni hosil qiluvchi indeks tanlovlari soni mod 1e9+7
# O(nm+n+m) vaqt, O(m+1) yordamchi xotira
# Kirish s,t. Chiqish t ni hosil qiladigan indeks tanlovlari soni.
def solve(a):
    s,t=a;mod=1000000007
    d=[1]+[0]*len(t)  # Bo‘sh namuna uchun bitta tanlov.
    for c in s:
        # TUZOQ: o‘ngdan chapga yurish, bir indeksni ikki marta ishlatmaslik.
        for j in range(len(t),0,-1):
            if c==t[j-1]:d[j]=(d[j]+d[j-1])%mod
    return str(d[-1])

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read().splitlines()))
