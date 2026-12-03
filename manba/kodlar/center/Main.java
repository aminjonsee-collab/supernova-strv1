import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Markazdan kengaytirish
// Kirish/chiqish: 1 satr → palindromik qism satrlar soni (takrorlar bilan)
// Murakkablik: O(n²) vaqt, O(1) yordamchi xotira
// 
public class Main {
    static String solve(String[] a){
        String s=a[0];long ans=0;
        for(int c=0;c<2*s.length()-1;c++){
            int l=c/2,r=(c+1)/2;
            while(l>=0&&r<s.length()&&s.charAt(l)==s.charAt(r)){ans++;l--;r++;}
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
