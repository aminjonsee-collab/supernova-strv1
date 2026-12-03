import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Taqiqlangan namunasiz ikkilik satrlar
// p (a,b; bo‘sh emas); n → uzunligi n bo‘lgan mosliksiz satrlar soni mod 10^9+7
// O(nm+m) vaqt, O(m) xotira
public class Main {
    static String solve(String[] a) {
        String p=a[0];int n=Integer.parseInt(a[1]),m=p.length(),MOD=1000000007;int[] pi=new int[m];
        for(int i=1;i<m;i++){int j=pi[i-1];while(j>0&&p.charAt(i)!=p.charAt(j))j=pi[j-1];if(p.charAt(i)==p.charAt(j))j++;pi[i]=j;}
        int[][] go=new int[m][2];for(int j=0;j<m;j++)for(int c=0;c<2;c++){if(p.charAt(j)=='a'+c)go[j][c]=j+1;else if(j>0)go[j][c]=go[pi[j-1]][c];}
        long[] dp=new long[m];dp[0]=1;
        for(int i=0;i<n;i++){long[] next=new long[m];for(int j=0;j<m;j++)for(int v:go[j])if(v<m)next[v]=(next[v]+dp[j])%MOD;dp=next;}
        long ans=0;for(long x:dp)ans=(ans+x)%MOD;return ""+ans;
    }
    public static void main(String[] args) throws Exception {
        // UTF-8 qatorlarini o‘qib, solve natijasini chiqaramiz.
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
