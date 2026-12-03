# Hamming masofasi bilan sodda qidiruv
# Kirish/chiqish: s; p; k → ko‘pi bilan k farqli indekslar
# Murakkablik: O(nm) vaqt, O(k_natija) natija xotirasi
import sys
def solve(a):
    # Har siljishni mustaqil tekshiramiz; p bo‘sh emas, k >= 0.
    s,p=a[:2]; k=int(a[2]); ans=[]
    for i in range(len(s)-len(p)+1):
        diff=0
        for j,c in enumerate(p):
            diff += s[i+j]!=c
            # TUZOQ: bitta farq qolgan joylar tekshirilmasligini anglatmaydi.
            if diff>k: break
        if diff<=k: ans.append(str(i))
    return ' '.join(ans)

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
