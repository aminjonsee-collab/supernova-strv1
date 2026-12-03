import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Suffiks avtomat qurish: turli qism satrlar
// Kirish/chiqish: 1 satr → turli bo‘sh bo‘lmagan qism satrlar soni
// Murakkablik: O(n) vaqt, O(n) xotira (qat’iy alifbo)
// 
public class Main {
    // Suffiks avtomat: holat va klonlarni qurish. O(n) qat’iy alifboda.
    static class SAM {
        int[][] go;int[] len,link;int size=1,last=0;
        SAM(String s){int cap=2*s.length()+1;go=new int[cap][26];len=new int[cap];link=new int[cap];link[0]=-1;
            for(char ch:s.toCharArray()){int c=ch-'a',cur=size++;len[cur]=len[last]+1;int p=last;
                while(p>=0&&go[p][c]==0){go[p][c]=cur;p=link[p];}
                if(p>=0){int q=go[p][c];if(len[p]+1==len[q])link[cur]=q;else{
                    int clone=size++;go[clone]=go[q].clone();len[clone]=len[p]+1;link[clone]=link[q];
                    while(p>=0&&go[p][c]==q){go[p][c]=clone;p=link[p];}link[q]=link[cur]=clone;
                }}last=cur;
            }
        }
    }

    static String solve(String[] a){SAM s=new SAM(a[0]);long ans=0;for(int v=1;v<s.size;v++)ans+=s.len[v]-s.len[s.link[v]];return ""+ans;}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
