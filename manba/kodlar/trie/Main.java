import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Trie: prefiks bo‘yicha sanash
// Kirish/chiqish: n q; n so‘z; q prefiks → har prefiksga mos so‘zlar soni (takror bilan)
// Murakkablik: O(L+Q) vaqt, O(L) xotira
// 
public class Main {
    static String solve(String[] a){
        String[] t=a[0].split(" ");int n=Integer.parseInt(t[0]),q=Integer.parseInt(t[1]);
        ArrayList<int[]> go=new ArrayList<>();ArrayList<Integer> cnt=new ArrayList<>();go.add(new int[26]);cnt.add(0);
        for(int i=1;i<=n;i++){int v=0;cnt.set(v,cnt.get(v)+1);
            for(char ch:a[i].toCharArray()){int c=ch-'a';if(go.get(v)[c]==0){go.get(v)[c]=go.size();go.add(new int[26]);cnt.add(0);}v=go.get(v)[c];cnt.set(v,cnt.get(v)+1);}
        }
        StringJoiner out=new StringJoiner("\n");
        for(int i=n+1;i<=n+q;i++){int v=0;for(char ch:a[i].toCharArray()){v=go.get(v)[ch-'a'];if(v==0){v=-1;break;}}out.add(""+(v<0?0:cnt.get(v)));}
        return out.toString();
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
