import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Z-funksiya
// Kirish/chiqish: 1 satr → Z massivi (Z[0]=0)
// Murakkablik: O(n) vaqt, O(n) xotira
// 
public class Main {
    // [l,r) oyna, r kirmaydi. O(n).
    static int[] zfunc(String s) {
        int n=s.length(),l=0,r=0; int[] z=new int[n];
        for(int i=1;i<n;i++){
            if(i<r)z[i]=Math.min(r-i,z[i-l]);
            while(i+z[i]<n&&s.charAt(z[i])==s.charAt(i+z[i]))z[i]++;
            if(i+z[i]>r){l=i;r=i+z[i];}
        }return z;
    }

    static String solve(String[] a){return join(zfunc(a[0]));}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
