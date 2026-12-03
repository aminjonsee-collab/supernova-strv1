import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Sodda qidiruv
// Kirish/chiqish: matn; namuna (bo‘sh emas) → mosliklarning 0-indekslari
// Murakkablik: O(nm) vaqt, O(k) natija xotirasi
// 
public class Main {
    static String solve(String[] a) {
        String s=a[0],p=a[1]; StringJoiner out=new StringJoiner(" ");
        for(int i=0;i+p.length()<=s.length();i++) {
            int j=0; while(j<p.length()&&s.charAt(i+j)==p.charAt(j)) j++;
            if(j==p.length()) out.add(""+i);
        } return out.toString();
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
