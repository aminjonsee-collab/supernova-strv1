# Trie: prefiks bo‘yicha sanash

**Format:** n q; n so‘z; q prefiks → har prefiksga mos so‘zlar soni (takror bilan)

**Murakkablik:** O(L+Q) vaqt, O(L) xotira

**Benchmark o‘lchami:** 30000 so‘z va 30000 so‘rov, uzunlik 10



Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
