import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Rekursiv tushish: arifmetik ifoda
// Kirish/chiqish: 1 to‘g‘ri ifoda, 0..9 raqamlari, + - * va qavslar → mod 1e9+7 natija
// Murakkablik: O(n) vaqt, O(h) stek xotirasi
// Faqat to‘g‘ri ifodalar, bir xonali sonlar; unary minus va xato sintaksisni aniqlash yo‘q.
public class Main {
    static final long M=1000000007L;
    static class Parser{String s;int i;Parser(String s){this.s=s.replace(" ","");}long atom(){if(s.charAt(i)=='('){i++;long v=expr();i++;return v;}return s.charAt(i++)-'0';}long term(){long v=atom();while(i<s.length()&&s.charAt(i)=='*'){i++;v=v*atom()%M;}return v;}long expr(){long v=term();while(i<s.length()&&(s.charAt(i)=='+'||s.charAt(i)=='-')){char c=s.charAt(i++);long x=term();v=(c=='+'?v+x:v-x+M)%M;}return v;}}
    static String solve(String[] a){return ""+new Parser(a[0]).expr();}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
