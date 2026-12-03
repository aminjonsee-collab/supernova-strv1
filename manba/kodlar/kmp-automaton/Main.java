import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// KMP avtomati
// Kirish/chiqish: matn; namuna (bo‘sh emas) → moslik indekslari
// Murakkablik: O(26m+n) vaqt, O(26m+k) xotira
// Qabul holati uchun ham o‘tishlar quriladi; shunda ustma-ust mosliklar saqlanadi.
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
        String s=a[0],p=a[1]; int m=p.length(); int[] pi=prefix(p); int[][] go=new int[m+1][26];
        for(int j=0;j<=m;j++) for(int c=0;c<26;c++) {
            if(j<m&&p.charAt(j)-'a'==c) go[j][c]=j+1;
            else if(j>0) go[j][c]=go[pi[j-1]][c];
        }
        StringJoiner out=new StringJoiner(" "); int j=0;
        for(int i=0;i<s.length();i++){j=go[j][s.charAt(i)-'a'];if(j==m)out.add(""+(i-m+1));}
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
