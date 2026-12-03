// Berilgan namunani qism ketma-ketlik sifatida sanash
// s; t → t ni hosil qiluvchi indeks tanlovlari soni mod 1e9+7
// O(nm+n+m) vaqt, O(m+1) yordamchi xotira
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
public class Main {
    // Kirish s,t; chiqish indeks tanlovlari soni. O(nm) vaqt, O(m) xotira.
    static String solve(String[] a){
        String s=a[0],t=a[1];int[] d=new int[t.length()+1];d[0]=1;
        for(int i=0;i<s.length();i++){
            // O‘ngdan chapga: eski d[j-1] hali saqlangan.
            for(int j=t.length();j>0;j--)if(s.charAt(i)==t.charAt(j-1))d[j]=(d[j]+d[j-1])%1000000007;
        }return ""+d[t.length()];
    }

    // UTF-8 qatorlarini o‘qish; bo‘sh qator ham saqlanadi.
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
