# Trie ustida o‘yin DP

**Format:** n; n so‘z → birinchi o‘yinchi yutadimi? WIN/LOSE (navbatda mavjud qirraga yurish; yurish yo‘q bo‘lsa yutqazadi)

**Murakkablik:** O(L) vaqt, O(L) xotira

**Benchmark o‘lchami:** 30000 so‘z, uzunlik 10

So‘z tugaganida emas, qirra qolmaganida o‘yin tugaydi.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
