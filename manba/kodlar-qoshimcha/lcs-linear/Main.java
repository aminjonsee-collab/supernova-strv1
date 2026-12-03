// LCS uzunligi — bir qatorli DP
// ikki kichik lotin satri → LCS uzunligi
// O(nm+n+m) vaqt, O(min(n,m)) yordamchi xotira
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
public class Main {
    // Ikki satr; chiqish optimal uzunlik. O(nm) vaqt, O(min(n,m)) xotira.
    static String solve(String[] a) {
        String s=a[0],t=a[1];
        if(t.length()>s.length()){String z=s;s=t;t=z;}
        int[] d=new int[t.length()+1];
        for(int i=0;i<s.length();i++){
            int diag=0;
            for(int j=1;j<=t.length();j++){
                int top=d[j]; // Eski qatorni yo‘qotishdan oldin saqlaymiz.
                d[j]=s.charAt(i)==t.charAt(j-1)?diag+1:Math.max(top,d[j-1]);
                diag=top;
            }
        }
        return ""+d[t.length()];
    }

    // UTF-8 qatorlarini o‘qish; bo‘sh qator ham saqlanadi.
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
