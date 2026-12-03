import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Aho–Corasick — birinchi uchrash
// matn; q; q bo‘sh bo‘lmagan namuna → birinchi boshlanish indeksi (0-based), yo‘q bo‘lsa −1
// O(26L+n+q) vaqt, O(26L+q) xotira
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
        String s=a[0];String[] ps=Arrays.copyOfRange(a,2,2+Integer.parseInt(a[1]));AC ac=new AC(ps);
        int inf=s.length()+1;int[] first=new int[ac.go.size()];Arrays.fill(first,inf);int v=0;
        for(int i=0;i<s.length();i++){v=ac.go.get(v)[s.charAt(i)-'a'];first[v]=Math.min(first[v],i);}
        for(int i=ac.order.length-1;i>=0;i--){v=ac.order[i];first[ac.fail[v]]=Math.min(first[ac.fail[v]],first[v]);}
        StringJoiner out=new StringJoiner("\n");for(int i=0;i<ps.length;i++){int x=first[ac.ends[i]];out.add(""+(x==inf?-1:x-ps[i].length()+1));}return out.toString();
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
