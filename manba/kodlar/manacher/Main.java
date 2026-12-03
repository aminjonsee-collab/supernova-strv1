import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Manacher
// Kirish/chiqish: 1 satr → barcha palindromik qism satrlar soni
// Murakkablik: O(n) vaqt, O(n) xotira
// 
public class Main {
    static String solve(String[] a){
        String s=a[0];int n=s.length();long ans=0;
        for(int even=0;even<=1;even++){
            int[] d=new int[n];int l=0,r=-1;
            for(int i=0;i<n;i++){
                int k=i>r?1-even:Math.min(d[l+r-i+even],r-i+1);
                while(i-k-even>=0&&i+k<n&&s.charAt(i-k-even)==s.charAt(i+k))k++;
                d[i]=k;ans+=k; // TUZOQ: n(n+1)/2 int ga sig‘masligi mumkin.
                if(i+k-1>r){l=i-k+1-even;r=i+k-1;}
            }
        }return ""+ans;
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
