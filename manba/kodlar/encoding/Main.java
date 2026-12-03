import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Belgilar va Unicode
// Kirish/chiqish: 1 satr → Unicode kod nuqtalari (o‘nlik)
// Murakkablik: O(n) vaqt, O(n) xotira
// Faqat bu dastur to‘liq Unicode kod nuqtalari bilan; qolganlari kichik lotin ASCII alifbosiga mo‘ljallangan.
public class Main {
    static String solve(String[] a) {
        // TUZOQ: char UTF-16 birlik, emoji ikki char bo‘lishi mumkin.
        return join(a[0].codePoints().toArray());
    }
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
