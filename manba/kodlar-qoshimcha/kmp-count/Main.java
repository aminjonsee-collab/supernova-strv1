import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// KMP: mosliklar soni
// s; p (bo‘sh emas) → mosliklar soni
// O(n+m) vaqt, O(m) yordamchi xotira
public class Main {
    static String solve(String[] a) {
        String s=a[0],p=a[1];int m=p.length();int[] pi=new int[m];
        for(int i=1;i<m;i++){int j=pi[i-1];while(j>0&&p.charAt(i)!=p.charAt(j))j=pi[j-1];if(p.charAt(i)==p.charAt(j))j++;pi[i]=j;}
        int j=0,ans=0;
        for(int i=0;i<s.length();i++){char c=s.charAt(i);while(j>0&&c!=p.charAt(j))j=pi[j-1];if(c==p.charAt(j))j++;if(j==m){ans++;j=pi[j-1];}}
        return ""+ans;
    }
    public static void main(String[] args) throws Exception {
        // UTF-8 qatorlarini o‘qib, solve natijasini chiqaramiz.
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
