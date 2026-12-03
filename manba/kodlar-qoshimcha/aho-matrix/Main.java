import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Aho–Corasick — matritsa darajalash
// n q (0 ≤ n ≤ 10^18); q bo‘sh bo‘lmagan a/b namuna; V ≤ 80 → xavfsiz satrlar soni mod 10^9+7
// O(26L+V³ log(n+1)) vaqt, O(V²) xotira
public class Main {
    static class AC {
        ArrayList<int[]> go=new ArrayList<>();int[] fail,ends,order;
        AC(String[] ps){
            go.add(new int[26]);ends=new int[ps.length];
            for(int i=0;i<ps.length;i++){int v=0;for(char ch:ps[i].toCharArray()){int c=ch-'a';if(go.get(v)[c]==0){go.get(v)[c]=go.size();go.add(new int[26]);}v=go.get(v)[c];}ends[i]=v;}
            fail=new int[go.size()];order=new int[go.size()-1];int k=0;ArrayDeque<Integer> q=new ArrayDeque<>();
            for(int u:go.get(0))if(u!=0)q.add(u);
            while(!q.isEmpty()){int v=q.remove();order[k++]=v;for(int c=0;c<26;c++){int u=go.get(v)[c];if(u!=0){fail[u]=go.get(fail[v])[c];q.add(u);}else go.get(v)[c]=go.get(fail[v])[c];}}
        }
    }

    // Kirish: stdin qatorlari; chiqish: masala javobi. Murakkablik yuqorida.
    static String solve(String[] a) {
        String[] h=a[0].trim().split("\\s+");long n=Long.parseLong(h[0]);int q=Integer.parseInt(h[1]);AC ac=new AC(Arrays.copyOfRange(a,1,q+1));int k=ac.go.size();boolean[] bad=new boolean[k];
        for(int v:ac.ends)bad[v]=true;for(int v:ac.order)bad[v]|=bad[ac.fail[v]];
        long M=1000000007L;long[][] mat=new long[k][k];for(int v=0;v<k;v++)if(!bad[v])for(int c=0;c<2;c++){int u=ac.go.get(v)[c];if(!bad[u])mat[v][u]++;}
        long[] d=new long[k];d[0]=1;
        while(n>0){if((n&1)==1){long[] e=new long[k];for(int i=0;i<k;i++)for(int j=0;j<k;j++)e[j]=(e[j]+d[i]*mat[i][j])%M;d=e;}n>>=1;
            if(n>0){long[][] b=new long[k][k];for(int i=0;i<k;i++)for(int t=0;t<k;t++)if(mat[i][t]!=0)for(int j=0;j<k;j++)b[i][j]=(b[i][j]+mat[i][t]*mat[t][j])%M;mat=b;}}
        long ans=0;for(long x:d)ans=(ans+x)%M;return ""+ans;
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
