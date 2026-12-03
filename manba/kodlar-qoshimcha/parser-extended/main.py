# Kirish: bitta ifoda; chiqish: modular natija yoki ERROR.
# Vaqt O(n), stek O(h). Qavs va unary zanjir chuqurligi 100 bilan cheklangan.
def solve(a):
    s=a[0] if a else ''; i=0; M=1000000007
    # Bo‘shliq tokenlar orasida o‘tkaziladi, son ichida emas.
    def peek():
        nonlocal i
        while i<len(s) and s[i] in ' \t\r\n': i+=1
        return s[i] if i<len(s) else ''
    # Atom: son yoki qavsli ifoda. Iste’mol qilingan tokenlar qaytmaydi.
    def atom(h):
        nonlocal i
        c=peek()
        if c=='(':
            i+=1; v=expr(h+1)
            if peek()!=')': raise ValueError()
            i+=1; return v
        if not c or not '0'<=c<='9': raise ValueError()
        v=0
        while i<len(s) and '0'<=s[i]<='9':
            v=(v*10+ord(s[i])-48)%M;i+=1
        return v
    # Unary ishoralar o‘ngdan bog‘lanadi, bu operatorlar uchun paritet yetarli.
    def unary(h):
        nonlocal i
        if h>100: raise ValueError()
        sign=1
        while peek() in ('+','-'):
            if s[i]=='-': sign=-sign
            i+=1
        return sign*atom(h)%M
    def term(h):
        nonlocal i
        v=unary(h)
        while peek()=='*':
            i+=1;v=v*unary(h)%M
        return v
    def expr(h):
        nonlocal i
        v=term(h)
        while peek() in ('+','-'):
            op=s[i];i+=1;x=term(h)
            v=(v+x if op=='+' else v-x)%M
        return v
    try:
        v=expr(0)
        # TUZOQ: yaroqli prefiks yetmaydi, EOF shart.
        if peek(): raise ValueError()
        return str(v)
    except ValueError:
        return 'ERROR'

if __name__ == '__main__':
    import sys
    print(solve(sys.stdin.read().splitlines()))
