import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Tez kiritish va chiqarish
// Kirish/chiqish: 1-qator q; keyingi q satr → har birining uzunligi
// Murakkablik: O(N) vaqt (N jami belgi), O(N) xotira (kirish va chiqish)
// 
public class Main {
    static String solve(String[] a) {
        int q=Integer.parseInt(a[0]);
        StringJoiner out=new StringJoiner("\n");
        for(int i=1;i<=q;i++) out.add(""+a[i].length());
        return out.toString();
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
