import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Booth: minimal siklik siljish
// Kirish/chiqish: 1 satr → leksikografik eng kichik siklik siljish
// Murakkablik: O(n) vaqt, O(n) xotira
// Ikki nomzodli chiziqli minimal rotatsiya varianti; klassik failure-jadvalli Booth shakli emas.
public class Main {
    static String solve(String[] a){String s=a[0];int n=s.length();if(n==0)return "";String t=s+s;int i=0,j=1,k=0;while(i<n&&j<n&&k<n){if(t.charAt(i+k)==t.charAt(j+k)){k++;continue;}if(t.charAt(i+k)>t.charAt(j+k))i+=k+1;else j+=k+1;if(i==j)j++;k=0;}int p=Math.min(i,j);return t.substring(p,p+n);}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
