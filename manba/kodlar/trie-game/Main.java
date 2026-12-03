import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Trie ustida o‘yin DP
// Kirish/chiqish: n; n so‘z → birinchi o‘yinchi yutadimi? WIN/LOSE (navbatda mavjud qirraga yurish; yurish yo‘q bo‘lsa yutqazadi)
// Murakkablik: O(L) vaqt, O(L) xotira
// So‘z tugaganida emas, qirra qolmaganida o‘yin tugaydi.
public class Main {
    static String solve(String[] a){
        ArrayList<int[]> go=new ArrayList<>();go.add(new int[26]);
        for(int i=1;i<=Integer.parseInt(a[0]);i++){int v=0;for(char ch:a[i].toCharArray()){int c=ch-'a';if(go.get(v)[c]==0){go.get(v)[c]=go.size();go.add(new int[26]);}v=go.get(v)[c];}}
        boolean[] win=new boolean[go.size()];
        for(int v=go.size()-1;v>=0;v--)for(int u:go.get(v))if(u!=0&&!win[u])win[v]=true;
        return win[0]?"WIN":"LOSE";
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
