import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Aho–Corasick: har namunaning moslik soni
// Kirish/chiqish: matn; q; q bo‘sh bo‘lmagan namuna → har biri uchun son
// Murakkablik: O(26L+n+q) vaqt, O(26L+q) xotira
// Dictionary/output havolalari bu sanash variantida kerak emas; keyingi vizualizatorda alohida.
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
        AC ac=new AC(Arrays.copyOfRange(a,2,2+Integer.parseInt(a[1])));int[] cnt=new int[ac.go.size()];int v=0;
        for(char c:a[0].toCharArray()){v=ac.go.get(v)[c-'a'];cnt[v]++;}
        for(int i=ac.order.length-1;i>=0;i--){v=ac.order[i];cnt[ac.fail[v]]+=cnt[v];}
        StringJoiner out=new StringJoiner("\n");for(int u:ac.ends)out.add(""+cnt[u]);return out.toString();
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
