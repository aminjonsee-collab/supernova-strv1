import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Prefiks sanash: anagramma oynalari
// Kirish/chiqish: matn; namuna → anagramma oynalari soni (namuna bo‘sh emas)
// Murakkablik: O(n+m) vaqt, O(26) xotira
// 
public class Main {
    static String solve(String[] a) {
        String s=a[0],p=a[1]; int m=p.length(),ans=0; int[] d=new int[26];
        for(char c:p.toCharArray()) d[c-'a']--;
        for(int i=0;i<s.length();i++) {
            d[s.charAt(i)-'a']++;
            if(i>=m) d[s.charAt(i-m)-'a']--;
            boolean ok=true; for(int x:d) if(x!=0){ok=false;break;}
            if(i+1>=m && ok) ans++;
        } return ""+ans;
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
