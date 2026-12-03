import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Edit distance: ikki qatorli DP
// Kirish/chiqish: ikki satr → Levenshtein masofasi
// Murakkablik: O(nm) vaqt, O(min(n,m)) yordamchi xotira
// Masofani hisoblaydi, amallar yo‘lini Hirschberg usulida tiklash hali yo‘q.
public class Main {
    static String solve(String[] a){String s=a[0],t=a[1];if(t.length()>s.length()){String tmp=s;s=t;t=tmp;}int m=t.length();int[] d=new int[m+1];for(int j=0;j<=m;j++)d[j]=j;for(int i=1;i<=s.length();i++){int[] e=new int[m+1];e[0]=i;for(int j=1;j<=m;j++)e[j]=Math.min(Math.min(d[j]+1,e[j-1]+1),d[j-1]+(s.charAt(i-1)==t.charAt(j-1)?0:1));d=e;}return ""+d[m];}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
