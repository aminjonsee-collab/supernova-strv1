// Hirschberg — Levenshtein tekislashini tiklash
// ikki a–z satri → masofa; keyingi ikki qator tekislangan satrlar (- bo‘shliq)
// O(nm+n+m) vaqt, O(m+log(n+1)) ishchi xotira, O(n+m) chiqish; m ikkinchi satr uzunligi
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
public class Main {
    // Kirish: ikki satr. Chiqish: masofa va optimal tekislash.
    static String solve(String[] a) {
        String s=a[0],t=a[1];StringBuilder x=new StringBuilder(),y=new StringBuilder();
        align(s,t,0,s.length(),0,t.length(),x,y);
        int cost=0;for(int i=0;i<x.length();i++)if(x.charAt(i)!=y.charAt(i))cost++;
        return cost+"\n"+x+"\n"+y;
    }
    // Interval uchun DP qatori; reverse teskari yo‘nalish. O(nm) vaqt, O(m) xotira.
    static int[] row(String s,String t,int l,int r,int u,int v,boolean rev){
        int m=v-u;int[] d=new int[m+1],e=new int[m+1];
        for(int j=0;j<=m;j++)d[j]=j;
        for(int i=0;i<r-l;i++){
            char c=s.charAt(rev?r-1-i:l+i);e[0]=i+1;
            for(int j=1;j<=m;j++){
                char z=t.charAt(rev?v-j:u+j-1);
                e[j]=Math.min(Math.min(d[j]+1,e[j-1]+1),d[j-1]+(c==z?0:1));
            }
            int[] tmp=d;d=e;e=tmp;
        }return d;
    }
    // Eng arzon o‘rta kesim; massivlar bu funksiya tugaganda kerak bo‘lmaydi.
    static int split(String s,String t,int l,int mid,int r,int u,int v){
        int[] f=row(s,t,l,mid,u,v,false),b=row(s,t,mid,r,u,v,true);
        int best=Integer.MAX_VALUE,k=0,m=v-u;
        for(int j=0;j<=m;j++)if(f[j]+b[m-j]<best){best=f[j]+b[m-j];k=j;}
        return u+k;
    }
    // Optimal tekislashni chiqishga qo‘shish. TUZOQ: substring nusxalari yo‘q.
    static void align(String s,String t,int l,int r,int u,int v,StringBuilder x,StringBuilder y){
        int n=r-l,m=v-u;
        if(n==0){for(int j=u;j<v;j++){x.append('-');y.append(t.charAt(j));}return;}
        if(m==0){for(int i=l;i<r;i++){x.append(s.charAt(i));y.append('-');}return;}
        if(n==1){int j=u;for(int k=u;k<v;k++)if(t.charAt(k)==s.charAt(l)){j=k;break;}
            for(int k=u;k<v;k++){x.append(k==j?s.charAt(l):'-');y.append(t.charAt(k));}return;}
        if(m==1){int i=l;for(int k=l;k<r;k++)if(s.charAt(k)==t.charAt(u)){i=k;break;}
            for(int k=l;k<r;k++){x.append(s.charAt(k));y.append(k==i?t.charAt(u):'-');}return;}
        int mid=(l+r)/2,k=split(s,t,l,mid,r,u,v);
        align(s,t,l,mid,u,k,x,y);align(s,t,mid,r,k,v,x,y);
    }

    // UTF-8 qatorlarini o‘qish; bo‘sh qator ham saqlanadi.
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
