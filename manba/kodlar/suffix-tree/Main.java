import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Siqilgan suffiks daraxti: SA va LCP orqali
// Kirish/chiqish: 1 satr → sentinel qo‘shilgan siqilgan suffiks daraxti qirralari soni
// Murakkablik: O(n log² n) vaqt, O(n) xotira
// Ukkonen onlayn algoritmi emas; SA/LCP asosidagi konseptual siqilgan daraxt. Sentinel $ kirishda bo‘lmaydi.
public class Main {
    // Ikkilantirish va juft ranklarni saralash, O(n log² n).
    static int[] suffixArray(String s){
        int n=s.length();Integer[] sa=new Integer[n];int[] rank=new int[n];for(int i=0;i<n;i++){sa[i]=i;rank[i]=s.charAt(i);}
        for(int k=1;k<n;k*=2){final int step=k;final int[] r=rank;
            Arrays.sort(sa,(i,j)->{int d=Integer.compare(r[i],r[j]);return d!=0?d:Integer.compare(i+step<n?r[i+step]:-1,j+step<n?r[j+step]:-1);});
            int[] nr=new int[n];for(int j=1;j<n;j++){int i=sa[j],h=sa[j-1];nr[i]=nr[h]+((r[i]!=r[h]||(i+k<n?r[i+k]:-1)!=(h+k<n?r[h+k]:-1))?1:0);}
            rank=nr;if(rank[sa[n-1]]==n-1)break;
        }return Arrays.stream(sa).mapToInt(Integer::intValue).toArray();
    }
    // Kasai, qo‘shni suffikslar LCP massivi. O(n).
    static int[] lcpArray(String s,int[] sa){
        int n=s.length(),h=0;int[] rank=new int[n],lcp=new int[Math.max(0,n-1)];for(int j=0;j<n;j++)rank[sa[j]]=j;
        for(int i=0;i<n;i++){int j=rank[i];if(j==n-1){h=0;continue;}int k=sa[j+1];while(i+h<n&&k+h<n&&s.charAt(i+h)==s.charAt(k+h))h++;lcp[j]=h;h=Math.max(0,h-1);}
        return lcp;
    }

    static String solve(String[] a){String s=a[0]+"$";int n=s.length();int[] sa=suffixArray(s),lcp=lcpArray(s,sa),depth=new int[2*n+1],parent=new int[2*n+1],last=new int[2*n+1],stack=new int[2*n+1];int top=0,size=1;Arrays.fill(last,-1);for(int i=0;i<n;i++){int d=i==0?0:lcp[i-1];while(depth[stack[top]]>d)top--;int v=stack[top];if(depth[v]<d){int child=last[v],u=size++;depth[u]=d;parent[u]=v;last[u]=child;parent[child]=u;last[v]=u;stack[++top]=u;v=u;}int u=size++;depth[u]=n-sa[i];parent[u]=v;last[v]=u;stack[++top]=u;}return ""+(size-1);}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
