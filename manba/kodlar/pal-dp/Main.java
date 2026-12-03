import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Palindrom DP: eng uzun palindromik qism ketma-ketlik
// Kirish/chiqish: 1 satr → maksimal uzunlik
// Murakkablik: O(n²) vaqt, O(n) xotira
// 
public class Main {
    static String solve(String[] a){
        String s=a[0];int n=s.length();int[] d=new int[n];
        for(int i=n-1;i>=0;i--){int prev=0;d[i]=1;
            for(int j=i+1;j<n;j++){int old=d[j];d[j]=s.charAt(i)==s.charAt(j)?prev+2:Math.max(d[j],d[j-1]);prev=old;}
        }return ""+(n==0?0:d[n-1]);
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
