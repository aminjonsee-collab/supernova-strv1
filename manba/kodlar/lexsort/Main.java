import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Leksikografik saralash
// Kirish/chiqish: q; q satr → tartiblangan satrlar
// Murakkablik: O(q L log q) vaqt, O(qL) xotira
// 
public class Main {
    static String solve(String[] a) {
        String[] v=Arrays.copyOfRange(a,1,1+Integer.parseInt(a[0]));
        Arrays.sort(v); // ASCII alifbosida tabiiy tartib mos keladi.
        return String.join("\n",v);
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
