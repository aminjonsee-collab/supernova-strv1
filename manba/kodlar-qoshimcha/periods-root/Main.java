import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Eng kichik to‘liq takrorlanadigan blok
// s (bo‘sh emas) → blok uzunligi va blok
// O(n) vaqt va xotira
public class Main {
    static String solve(String[] a) {
        String s=a[0];int n=s.length();int[] pi=new int[n];
        for(int i=1;i<n;i++){int j=pi[i-1];while(j>0&&s.charAt(i)!=s.charAt(j))j=pi[j-1];if(s.charAt(i)==s.charAt(j))j++;pi[i]=j;}
        int p=n-pi[n-1];if(n%p!=0)p=n;return p+" "+s.substring(0,p);
    }
    public static void main(String[] args) throws Exception {
        // UTF-8 qatorlarini o‘qib, solve natijasini chiqaramiz.
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
