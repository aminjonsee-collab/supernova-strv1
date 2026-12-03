# Ukkonen: O(n) vaqt (qat’iy alifbo), O(n) xotira.
# Qirra [start,end] bilan saqlanadi, -1 oxir joriy fazaga bog‘liq.
def tree(s, trace=None):
    s += '$'  # Noyob sentinel har suffiksni alohida bargga olib keladi.
    start, end, link, go = [-1], [-1], [0], [{}]
    # O(1): yangi tugun uchun qirra intervali va bo‘sh o‘tishlar.
    def node(l, r):
        start.append(l); end.append(r); link.append(0); go.append({})
        return len(go)-1
    # Faol tugun, qirra indeksi, faol uzunlik va kutilayotgan kengaytmalar.
    v = edge = length = rem = 0
    for pos, c in enumerate(s):
        rem += 1  # Yangi bir belgili suffiks ham kengaytmalar ro‘yxatiga qo‘shiladi.
        prev = -1  # Shu fazadagi hali bog‘lanmagan ichki tugun.
        while rem:
            if length == 0:
                edge = pos  # Faol nuqta tugunda: yangi qirra shu belgidan boshlanadi.
            ch = s[edge]
            u = go[v].get(ch, -1)
            if u == -1:
                go[v][ch] = node(pos, -1)
                if prev != -1:
                    link[prev] = v
                    prev = -1
                if trace is not None: trace.append((pos, rem, v, length, 'barg'))
            else:
                size = (pos if end[u] == -1 else end[u])-start[u]+1
                if length >= size:
                    # Skip/count: butun qirrani qayta belgilab o‘tmaymiz.
                    edge += size; length -= size; v = u
                    continue
                if s[start[u]+length] == c:
                    if prev != -1: link[prev] = v
                    length += 1  # Qoida 3: implicit suffiks kengaydi, rem saqlanadi.
                    if trace is not None: trace.append((pos, rem, v, length, 'qoida 3'))
                    break
                # Mos kelmagan nuqtada qirrani ikkiga ajratamiz.
                split = node(start[u], start[u]+length-1)
                go[v][ch] = split
                go[split][c] = node(pos, -1)
                start[u] += length
                go[split][s[start[u]]] = u
                if prev != -1: link[prev] = split
                prev = split
                if trace is not None: trace.append((pos, rem, v, length, 'split'))
            rem -= 1  # Bitta suffiks uchun yangi barg hosil bo‘ldi.
            if v == 0 and length:
                length -= 1
                edge = pos-rem+1
            elif v != 0:
                v = link[v]  # Birinchi belgini tashlash; ildizdan qayta qidirmaymiz.
    return s, start, end, link, go

# Kirish: bitta satr. Chiqish: sentinel bilan daraxt qirralari soni.
def solve(a):
    return str(len(tree(a[0])[4])-1)

if __name__ == "__main__":
    import sys
    print(solve(sys.stdin.read().splitlines()))
