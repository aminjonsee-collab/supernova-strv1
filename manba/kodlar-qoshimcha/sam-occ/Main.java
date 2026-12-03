import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Suffiks avtomat — qism satr chastotalari
// s; q; q bo‘sh bo‘lmagan a–z so‘rov → ustma-ust uchrashlar soni
// O(n+Q) vaqt, O(n) xotira (qat’iy alifbo, bucket tartib)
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
        String s=a[0];SAM t=new SAM(s);int[] occ=new int[t.size];int v=0;
        for(char ch:s.toCharArray()){v=t.go[v][ch-'a'];occ[v]++;}
        int[] cnt=new int[s.length()+1],order=new int[t.size];for(int i=0;i<t.size;i++)cnt[t.len[i]]++;for(int i=1;i<cnt.length;i++)cnt[i]+=cnt[i-1];for(int i=t.size-1;i>=0;i--)order[--cnt[t.len[i]]]=i;
        for(int i=t.size-1;i>0;i--){v=order[i];occ[t.link[v]]+=occ[v];}
        StringJoiner out=new StringJoiner("\n");for(int i=0;i<Integer.parseInt(a[1]);i++){v=0;for(char ch:a[2+i].toCharArray()){v=t.go[v][ch-'a'];if(v==0)break;}out.add(""+(v==0?0:occ[v]));}return out.toString();
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
