import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// KMP qidiruvi
// Kirish/chiqish: matn; namuna (bo‘sh emas) → moslik indekslari
// Murakkablik: O(n+m) vaqt, O(m+k) xotira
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

    static String solve(String[] a) {
        String s=a[0],p=a[1]; int[] pi=prefix(p); int j=0;
        StringJoiner out=new StringJoiner(" ");
        for(int i=0;i<s.length();i++) {
            while(j>0&&s.charAt(i)!=p.charAt(j)) j=pi[j-1];
            if(s.charAt(i)==p.charAt(j)) j++;
            if(j==p.length()){out.add(""+(i-j+1));j=pi[j-1];}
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
