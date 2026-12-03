import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Duval: Lyndon faktorizatsiyasi
// Kirish/chiqish: 1 satr → Lyndon faktorlar bo‘shliq bilan
// Murakkablik: O(n) vaqt, O(n) chiqish xotirasi
// 
public class Main {
    static String solve(String[] a){String s=a[0];int n=s.length(),i=0;StringJoiner out=new StringJoiner(" ");while(i<n){int j=i+1,k=i;while(j<n&&s.charAt(k)<=s.charAt(j)){if(s.charAt(k)<s.charAt(j))k=i;else k++;j++;}int d=j-k;while(i<=k){out.add(s.substring(i,i+d));i+=d;}}return out.toString();}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
