import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Wildcard DP
// Kirish/chiqish: matn; namuna (? bitta, * istalgan uzunlik) → YES/NO
// Murakkablik: O(nm) vaqt, O(m) xotira
// Regex semantikasi boshqa; regex-dp alohida dastur.
public class Main {
    static String solve(String[] a){String s=a[0],p=a[1];int m=p.length();boolean[] d=new boolean[m+1];d[0]=true;for(int j=1;j<=m;j++)d[j]=d[j-1]&&p.charAt(j-1)=='*';for(char c:s.toCharArray()){boolean[] e=new boolean[m+1];for(int j=1;j<=m;j++){char x=p.charAt(j-1);e[j]=x=='*'?(e[j-1]||d[j]):d[j-1]&&(x=='?'||x==c);}d=e;}return d[m]?"YES":"NO";}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
