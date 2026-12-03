import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

public class Main {
    // Kirish: q ta so‘z; chiqish: maksimal juft LCP. O(q L log q + S).
    static String solve(String[] a) {
        int q = Integer.parseInt(a[0]);
        String[] words = Arrays.copyOfRange(a, 1, q + 1);
        Arrays.sort(words); // Bir xil prefiksli so‘zlar uzluksiz blokda turadi.
        int best = 0;
        for (int i = 1; i < q; i++) {
            String x = words[i-1], y = words[i];
            int j = 0, limit = Math.min(x.length(), y.length());
            while (j < limit && x.charAt(j) == y.charAt(j)) j++;
            best = Math.max(best, j);
        }
        return Integer.toString(best);
    }
    // UTF-8 qatorlarini o‘qib, natijani stdout ga yozadi.
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
