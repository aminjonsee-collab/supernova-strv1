import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Ikki ko‘rsatkich: takrorsiz eng uzun qism satr
// Kirish/chiqish: 1 satr → maksimal uzunlik
// Murakkablik: O(n) vaqt, O(26) yordamchi xotira
// 
public class Main {
    static String solve(String[] a) {
        int[] last=new int[26]; Arrays.fill(last,-1);
        int l=0,best=0; String s=a[0];
        for(int r=0;r<s.length();r++) {
            int k=s.charAt(r)-'a';
            l=Math.max(l,last[k]+1); // Oyna invariantini tiklaymiz.
            last[k]=r; best=Math.max(best,r-l+1);
        }
        return ""+best;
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
