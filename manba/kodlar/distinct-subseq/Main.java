import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Turli qism ketma-ketliklar soni
// Kirish/chiqish: 1 satr → turli bo‘sh bo‘lmagan qism ketma-ketliklar soni mod 1e9+7
// Murakkablik: O(n) vaqt, O(26) xotira
// 
public class Main {
    static String solve(String[] a){long mod=1000000007,d=1;long[] last=new long[26];for(char c:a[0].toCharArray()){int k=c-'a';long old=d;d=(2*d-last[k]+mod)%mod;last[k]=old;}return ""+((d-1+mod)%mod);}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
