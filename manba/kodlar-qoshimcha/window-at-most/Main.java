import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

public class Main {
    // Kirish: s,k; chiqish: yaroqli intervallar soni. O(n), O(26) joy.
    static String solve(String[] a) {
        String s = a[0]; int k = Integer.parseInt(a[1]);
        int[] cnt = new int[26]; int l = 0, distinct = 0;
        long ans = 0; // TUZOQ: n(n+1)/2 int ga sig‘masligi mumkin.
        for (int r = 0; r < s.length(); r++) {
            if (cnt[s.charAt(r)-'a']++ == 0) distinct++;
            while (distinct > k) {
                if (--cnt[s.charAt(l++)-'a'] == 0) distinct--;
            }
            ans += r - l + 1;
        }
        return Long.toString(ans);
    }
    // UTF-8 qatorlarini o‘qib, natijani stdout ga yozadi.
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
