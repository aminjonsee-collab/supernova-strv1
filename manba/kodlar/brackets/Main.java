import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Qavslar ketma-ketligi
// Kirish/chiqish: 1 satr (faqat ()[]{}) → YES yoki NO
// Murakkablik: O(n) vaqt, O(n) xotira
// 
public class Main {
    static String solve(String[] a) {
        ArrayDeque<Character> st=new ArrayDeque<>();
        for(char c:a[0].toCharArray()) {
            if(c=='('||c=='['||c=='{') st.push(c);
            else {
                char want=c==')'?'(':c==']'?'[':'{';
                if(st.isEmpty()||st.pop()!=want) return "NO";
            }
        } return st.isEmpty()?"YES":"NO";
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
