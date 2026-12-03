import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Suffiks avtomat — k-chi turli qism satr
// s; k (1 ≤ k ≤ 10^18) → leksikografik k-chi bo‘sh bo‘lmagan turli qism satr, mavjud bo‘lmasa NONE
// O(26n) vaqt, O(n) xotira (qat’iy alifbo)
public class Main {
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

    // Kirish: stdin qatorlari; chiqish: masala javobi. Murakkablik yuqorida.
    static String solve(String[] a) {
        String s=a[0];long k=Long.parseLong(a[1]);SAM t=new SAM(s);int[] cnt=new int[s.length()+1],order=new int[t.size];
        for(int i=0;i<t.size;i++)cnt[t.len[i]]++;for(int i=1;i<cnt.length;i++)cnt[i]+=cnt[i-1];for(int i=t.size-1;i>=0;i--)order[--cnt[t.len[i]]]=i;
        long[] dp=new long[t.size];for(int i=t.size-1;i>=0;i--){int v=order[i];for(int u:t.go[v])if(u!=0)dp[v]+=1+dp[u];}
        if(k<1||k>dp[0])return "NONE";StringBuilder out=new StringBuilder();int v=0;
        while(k>0){for(int c=0;c<26;c++){int u=t.go[v][c];if(u==0)continue;long b=1+dp[u];if(k>b){k-=b;continue;}out.append((char)('a'+c));v=u;k--;break;}}return out.toString();
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
