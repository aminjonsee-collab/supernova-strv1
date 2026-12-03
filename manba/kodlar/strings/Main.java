import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Satr va StringBuilder
// Kirish/chiqish: 1 satr → teskari satr
// Murakkablik: O(n) vaqt, O(n) xotira
// 
public class Main {
    static String solve(String[] a) {
        // StringBuilder o‘zgaruvchan; har safar yangi String yaratmaydi.
        return new StringBuilder(a[0]).reverse().toString();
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
