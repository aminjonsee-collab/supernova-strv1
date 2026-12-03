import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

public class Main {
    // Kirish: a–z satri; chiqish: 26 ta chastota. O(n) vaqt, O(26) joy.
    static String solve(String[] a) {
        int[] cnt = new int[26];
        for (int i = 0; i < a[0].length(); i++) {
            // TUZOQ: alifbo faqat a–z bo‘lgandagina ayirma 0..25.
            cnt[a[0].charAt(i) - 'a']++;
        }
        StringJoiner out = new StringJoiner(" ");
        for (int x : cnt) out.add(Integer.toString(x));
        return out.toString();
    }
    // UTF-8 qatorlarini o‘qib, natijani stdout ga yozadi.
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
