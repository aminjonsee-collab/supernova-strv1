import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Palindrom uzunligi × uchrashlar soni maksimumi
// Kirish/chiqish: Bir qator a–z satr → barcha turli palindromlar orasida max(uzunlik × uchrashlar). Bo‘sh satrga 0.
// Murakkablik: O(n) vaqt va O(n) xotira (qat’iy 26 belgili alifbo)
public class Main {
    // solve: kirish qatorlaridan javob satrini hisoblaydi.
    static String solve(String[] a) {
        String s=a[0];int n=s.length(),sz=2,last=1;
        int[] len=new int[n+2],link=new int[n+2];long[] occ=new long[n+2];int[][] go=new int[n+2][26];len[0]=-1;
        for(int i=0;i<n;i++) {
            char c=s.charAt(i);int x=c-'a',v=last;
            while(i-1-len[v]<0 || s.charAt(i-1-len[v])!=c)v=link[v];
            if(go[v][x]==0) {
                int u=sz++;go[v][x]=u;len[u]=len[v]+2;link[u]=1;
                if(len[u]>1){int w=link[v];while(i-1-len[w]<0 || s.charAt(i-1-len[w])!=c)w=link[w];link[u]=go[w][x];}
            }
            last=go[v][x];occ[last]++;
        }
        long best=0;
        // TUZOQ: ko‘paytma int chegarasidan oshishi mumkin.
        for(int v=sz-1;v>=2;v--){best=Math.max(best,len[v]*occ[v]);occ[link[v]]+=occ[v];}
        return Long.toString(best);
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
