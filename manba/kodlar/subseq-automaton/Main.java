import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Qism ketma-ketlik avtomati
// Kirish/chiqish: s; q; q namuna → har biri s ning qism ketma-ketligimi? YES/NO
// Murakkablik: O(26n+L) vaqt, O(26n) xotira
// 
public class Main {
    static String solve(String[] a){String s=a[0];int n=s.length();int[][] go=new int[n+1][26];Arrays.fill(go[n],-1);for(int i=n-1;i>=0;i--){go[i]=go[i+1].clone();go[i][s.charAt(i)-'a']=i+1;}StringJoiner out=new StringJoiner("\n");for(int z=2;z<2+Integer.parseInt(a[1]);z++){int v=0;for(char c:a[z].toCharArray()){v=go[v][c-'a'];if(v<0)break;}out.add(v>=0?"YES":"NO");}return out.toString();}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
