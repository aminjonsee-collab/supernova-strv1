import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// LCS va yo‘lni tiklash
// Kirish/chiqish: ikki satr → LCS uzunligi; keyingi qator bir optimal LCS (tenglikda yuqoriga yurish)
// Murakkablik: O(nm) vaqt va xotira
// 
public class Main {
    static String solve(String[] a){String s=a[0],t=a[1];int n=s.length(),m=t.length();int[][] d=new int[n+1][m+1];for(int i=1;i<=n;i++)for(int j=1;j<=m;j++)d[i][j]=s.charAt(i-1)==t.charAt(j-1)?d[i-1][j-1]+1:Math.max(d[i-1][j],d[i][j-1]);int i=n,j=m;StringBuilder out=new StringBuilder();while(i>0&&j>0){if(s.charAt(i-1)==t.charAt(j-1)){out.append(s.charAt(i-1));i--;j--;}else if(d[i-1][j]>=d[i][j-1])i--;else j--;}return d[n][m]+"\n"+out.reverse();}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
