import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Shift-And
// Kirish/chiqish: matn; namuna (1..63 belgi) → moslik indekslari
// Murakkablik: O(n+m) vaqt, O(26+k) xotira (m≤63)
// Java long uchun namuna 63 belgidan oshmasin; uzun namuna uchun ko‘p so‘zli bitset alohida variant.
public class Main {
    static String solve(String[] a){
        String s=a[0],p=a[1];long[] mask=new long[26];
        for(int i=0;i<p.length();i++)mask[p.charAt(i)-'a']|=1L<<i;
        long state=0,end=1L<<(p.length()-1);StringJoiner out=new StringJoiner(" ");
        for(int i=0;i<s.length();i++){
            state=((state<<1)|1)&mask[s.charAt(i)-'a'];
            if((state&end)!=0)out.add(""+(i-p.length()+1));
        }return out.toString();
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
