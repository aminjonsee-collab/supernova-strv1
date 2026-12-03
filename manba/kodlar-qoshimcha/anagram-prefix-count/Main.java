import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

public class Main {
    // Kirish: s,q va [l,r),c so‘rovlari; chiqish: chastotalar.
    // O(26n+q) vaqt, O(26n) jadval va O(q) chiqish.
    static String solve(String[] a) {
        String s = a[0]; int q = Integer.parseInt(a[1]);
        int[][] p = new int[s.length()+1][26];
        for (int i = 0; i < s.length(); i++) {
            System.arraycopy(p[i], 0, p[i+1], 0, 26);
            p[i+1][s.charAt(i)-'a']++;
        }
        StringJoiner out = new StringJoiner("\n");
        for (int i = 0; i < q; i++) {
            StringTokenizer st = new StringTokenizer(a[i+2]);
            int l = Integer.parseInt(st.nextToken()), r = Integer.parseInt(st.nextToken());
            int c = st.nextToken().charAt(0)-'a';
            out.add(Integer.toString(p[r][c]-p[l][c]));
        }
        return out.toString();
    }
    // UTF-8 qatorlarini o‘qib, natijani stdout ga yozadi.
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
