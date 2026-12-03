import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Trie — mustaqil tokenlar uchun Grundy
// n q; n so‘z; q mavjud prefiks (bo‘sh qator = ildiz); bitta tokenni bitta qirra bo‘ylab siljitish → WIN/LOSE
// O(26L+Q) vaqt, O(L) xotira
public class Main {
    // Trie qurish va prefiks yo‘lini topish. O(L), O(|s|).
    static class Trie {
        ArrayList<int[]> go=new ArrayList<>(); ArrayList<Integer> end=new ArrayList<>();
        Trie(String[] a,int n){go.add(new int[26]);end.add(0);
            for(int i=1;i<=n;i++){int v=0;for(char ch:a[i].toCharArray()){
                int c=ch-'a';if(go.get(v)[c]==0){go.get(v)[c]=go.size();go.add(new int[26]);end.add(0);}v=go.get(v)[c];
            }end.set(v,end.get(v)+1);}}
        int walk(String s){int v=0;for(char ch:s.toCharArray()){v=go.get(v)[ch-'a'];if(v==0)return -1;}return v;}
    }
    // Kirish: stdin qatorlari; chiqish: masala javobi. Murakkablik yuqorida.
    static String solve(String[] a) {
        String[] h=a[0].trim().split("\\s+");int n=Integer.parseInt(h[0]),q=Integer.parseInt(h[1]);Trie t=new Trie(a,n);
        int[] g=new int[t.go.size()];
        for(int v=g.length-1;v>=0;v--){boolean[] used=new boolean[27];for(int u:t.go.get(v))if(u!=0)used[g[u]]=true;while(used[g[v]])g[v]++;}
        int ans=0;for(int i=0;i<q;i++)ans^=g[t.walk(a[n+1+i])];return ans==0?"LOSE":"WIN";
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
