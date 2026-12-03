import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Trie — aniq so‘z chastotasi
// n q; n so‘z; q so‘rov (a–z) → aniq so‘zning takrorlari
// O(L+Q) vaqt, O(L) xotira (qat’iy alifbo)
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
        StringJoiner out=new StringJoiner("\n");
        for(int i=0;i<q;i++){int v=t.walk(a[n+1+i]);out.add(""+(v<0?0:t.end.get(v)));}
        return out.toString();
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
