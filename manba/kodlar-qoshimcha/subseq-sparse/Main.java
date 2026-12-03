// Qism ketma-ketlik so‘rovlari — pozitsiyalar va ikkilik qidiruv
// s; q; q namuna → YES/NO (har biri alohida qator)
// O(n+L log(n+1)+q) vaqt, O(n+26) indeks xotirasi; L barcha namunalar uzunligi
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
public class Main {
    // Pozitsiyalar ro‘yxati va eng erta keyingi indeks. O(n+L log n) vaqt.
    static String solve(String[] a){
        String s=a[0];ArrayList<ArrayList<Integer>> pos=new ArrayList<>();
        for(int c=0;c<26;c++)pos.add(new ArrayList<>());
        for(int i=0;i<s.length();i++)pos.get(s.charAt(i)-'a').add(i);
        StringJoiner out=new StringJoiner("\n");
        for(int q=0;q<Integer.parseInt(a[1]);q++){
            int v=0;boolean ok=true;
            String pattern=a[q+2];
            for(int k=0;k<pattern.length();k++){
                char c=pattern.charAt(k);
                ArrayList<Integer> p=pos.get(c-'a');int l=0,r=p.size();
                while(l<r){int m=(l+r)/2;if(p.get(m)<v)l=m+1;else r=m;}
                if(l==p.size()){ok=false;break;}v=p.get(l)+1;
            }out.add(ok?"YES":"NO");
        }return out.toString();
    }

    // UTF-8 qatorlarini o‘qish; bo‘sh qator ham saqlanadi.
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
