# Barcha xos chegaralar
# Kirish/chiqish: s → o‘sish tartibida xos musbat chegara uzunliklari
# Murakkablik: O(n) vaqt va xotira
import sys
def solve(a):
    s=a[0]; pi=[0]*len(s)
    for i in range(1,len(s)):
        j=pi[i-1]
        while j and s[i]!=s[j]: j=pi[j-1]
        if s[i]==s[j]: j+=1
        pi[i]=j
    # Chegaraning chegarasi ham asl satr chegarasi.
    ans=[]; j=pi[-1] if s else 0
    while j:
        ans.append(str(j)); j=pi[j-1]
    return ' '.join(ans[::-1])

if __name__ == "__main__":
    print(solve(sys.stdin.read().splitlines()))
