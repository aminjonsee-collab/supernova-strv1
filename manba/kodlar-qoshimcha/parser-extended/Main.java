import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
public class Main {
    static final long M=1000000007L;
    // Parserning bitta kursori; qavslar uchun chuqurlik chegarasi.
    static class Parser {
        String s;int i;Parser(String s){this.s=s;}
        char peek(){while(i<s.length()&&" \t\r\n".indexOf(s.charAt(i))>=0)i++;return i<s.length()?s.charAt(i):'\0';}
        boolean digit(char c){return c>='0'&&c<='9';}
        long atom(int h){char c=peek();if(c=='('){i++;long v=expr(h+1);if(peek()!=')')throw new IllegalArgumentException();i++;return v;}
            if(!digit(c))throw new IllegalArgumentException();long v=0;
            while(i<s.length()&&digit(s.charAt(i)))v=(v*10+s.charAt(i++)-'0')%M;return v;}
        long unary(int h){if(h>100)throw new IllegalArgumentException();boolean neg=false;
            while(peek()=='+'||peek()=='-'){if(s.charAt(i++)=='-')neg=!neg;}long v=atom(h);return neg?(M-v)%M:v;}
        long term(int h){long v=unary(h);while(peek()=='*'){i++;v=v*unary(h)%M;}return v;}
        long expr(int h){long v=term(h);while(peek()=='+'||peek()=='-'){char op=s.charAt(i++);long x=term(h);v=(op=='+'?v+x:v-x+M)%M;}return v;}
    }
    // O(n) vaqt, O(h) stek. Sintaksis xatosi uchun ERROR.
    static String solve(String[] a){try{Parser p=new Parser(a.length==0?"":a[0]);long v=p.expr(0);p.peek();
        // TUZOQ: hamma belgilar iste’mol qilinganini tekshirish.
        if(p.i!=p.s.length())throw new IllegalArgumentException();return Long.toString(v);
    }catch(IllegalArgumentException e){return "ERROR";}}
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
