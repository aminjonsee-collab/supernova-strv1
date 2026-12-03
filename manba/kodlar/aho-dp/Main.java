import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Aho–Corasick ustida DP
// Kirish/chiqish: n q; q ta a/b dan iborat taqiqlangan namuna → uzunligi n bo‘lgan xavfsiz a/b satrlar soni mod 1e9+7
// Murakkablik: O(26L+nV) vaqt, O(26L) xotira (V holatlar)
// 
public class Main {
    // Trie + BFS orqali failure va to‘liq o‘tishlar. O(26L).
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

    static String solve(String[] a){
        String[] t=a[0].split(" ");int n=Integer.parseInt(t[0]),q=Integer.parseInt(t[1]),mod=1000000007;AC ac=new AC(Arrays.copyOfRange(a,1,q+1));int z=ac.go.size();boolean[] bad=new boolean[z];
        for(int v:ac.ends)bad[v]=true;for(int v:ac.order)bad[v]|=bad[ac.fail[v]];
        int[] d=new int[z];d[0]=1;
        for(int i=0;i<n;i++){int[] e=new int[z];for(int v=0;v<z;v++)if(d[v]!=0)for(int c=0;c<2;c++){int u=ac.go.get(v)[c];if(!bad[u])e[u]=(e[u]+d[v])%mod;}d=e;}
        long ans=0;for(int x:d)ans=(ans+x)%mod;return ""+ans;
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
