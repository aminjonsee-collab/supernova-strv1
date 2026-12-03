import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Prefiks funksiya
// Kirish/chiqish: 1 satr → pi massivi
// Murakkablik: O(n) vaqt, O(n) xotira
// 
public class Main {
    // pi[i] — eng uzun xos prefiks=suffiks uzunligi. O(n).
    static int[] prefix(String s) {
        int[] pi=new int[s.length()];
        for(int i=1;i<s.length();i++) {
            int j=pi[i-1];
            while(j>0&&s.charAt(i)!=s.charAt(j)) j=pi[j-1];
            if(s.charAt(i)==s.charAt(j)) j++;
            pi[i]=j;
        } return pi;
    }

    static String solve(String[] a) {return join(prefix(a[0]));}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
