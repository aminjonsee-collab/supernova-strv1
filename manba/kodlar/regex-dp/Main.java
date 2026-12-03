import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Regex DP: nuqta va yulduz
// Kirish/chiqish: matn; to‘g‘ri regex (. bitta, x* oldingi atom takrori) → YES/NO
// Murakkablik: O(nm) vaqt, O(m) xotira
// 
public class Main {
    static String solve(String[] a){String s=a[0],p=a[1];int m=p.length();boolean[] d=new boolean[m+1];d[0]=true;for(int j=2;j<=m;j++)if(p.charAt(j-1)=='*')d[j]=d[j-2];for(char c:s.toCharArray()){boolean[] e=new boolean[m+1];for(int j=1;j<=m;j++){char x=p.charAt(j-1);if(x=='*'){char y=p.charAt(j-2);e[j]=e[j-2]||(d[j]&&(y==c||y=='.'));}else e[j]=d[j-1]&&(x==c||x=='.');}d=e;}return d[m]?"YES":"NO";}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
