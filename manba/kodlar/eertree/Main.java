import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Palindromik daraxt (Eertree)
// Kirish/chiqish: 1 satr → turli palindromlar soni
// Murakkablik: O(n) vaqt va O(n) xotira (26 belgili alifbo)
// 
public class Main {
    static String solve(String[] a){
        String s=a[0];int n=s.length();int[] len=new int[n+2],link=new int[n+2];int[][] go=new int[n+2][26];len[0]=-1;int size=2,last=1;
        for(int i=0;i<n;i++){
            int c=s.charAt(i)-'a',v=last;
            while(i-1-len[v]<0||s.charAt(i-1-len[v])-'a'!=c)v=link[v];
            if(go[v][c]==0){
                int u=size++;len[u]=len[v]+2;link[u]=1;go[v][c]=u;
                if(len[u]>1){int w=link[v];while(i-1-len[w]<0||s.charAt(i-1-len[w])-'a'!=c)w=link[w];link[u]=go[w][c];}
            }last=go[v][c];
        }return ""+(size-2);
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
