import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

public class Main {
    // Kirish: s, [l,r); chiqish: o‘zgargan satr. O(n) vaqt va joy.
    static String solve(String[] a) {
        char[] arr = a[0].toCharArray();
        StringTokenizer st = new StringTokenizer(a[1]);
        int l = Integer.parseInt(st.nextToken());
        int r = Integer.parseInt(st.nextToken()) - 1; // O‘ng chegara ichki indeks.
        while (l < r) {
            char temp = arr[l];
            arr[l++] = arr[r];
            arr[r--] = temp;
        }
        return new String(arr);
    }
    // UTF-8 qatorlarini o‘qib, natijani stdout ga yozadi.
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
