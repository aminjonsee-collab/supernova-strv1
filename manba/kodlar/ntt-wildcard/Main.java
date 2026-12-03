import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Joker belgili moslashtirish: NTT (FFT ning modular varianti)
// Kirish/chiqish: matn; namuna (a-z va ?, bo‘sh emas, uzunligi ≤100000) → moslik indekslari
// Murakkablik: O(N log N) vaqt, O(N) xotira, N=keyingi 2 darajasi
// Kompleks sonli FFT emas; aniq NTT. N ≤ 2^23 bo‘lishi kerak, m ≤ 100000.
public class Main {
    static final long M=998244353L,G=3;
    static long pow(long x,long n){long r=1;while(n>0){if((n&1)!=0)r=r*x%M;x=x*x%M;n>>=1;}return r;}
    // Bit reversal va butterfly: O(N log N).
    static void ntt(long[] a,boolean inv){int n=a.length,j=0;for(int i=1;i<n;i++){int bit=n>>1;while((j&bit)!=0){j^=bit;bit>>=1;}j^=bit;if(i<j){long t=a[i];a[i]=a[j];a[j]=t;}}
        for(int k=2;k<=n;k*=2){long root=pow(G,(M-1)/k);if(inv)root=pow(root,M-2);for(int i=0;i<n;i+=k){long w=1;for(int z=i;z<i+k/2;z++){long u=a[z],v=a[z+k/2]*w%M;a[z]=(u+v)%M;a[z+k/2]=(u-v+M)%M;w=w*root%M;}}}
        if(inv){long t=pow(n,M-2);for(int i=0;i<n;i++)a[i]=a[i]*t%M;}}
    static long[] conv(long[] x,long[] y){int n=1;while(n<x.length+y.length-1)n*=2;x=Arrays.copyOf(x,n);y=Arrays.copyOf(y,n);ntt(x,false);ntt(y,false);for(int i=0;i<n;i++)x[i]=x[i]*y[i]%M;ntt(x,true);return x;}
    static String solve(String[] a){String s=a[0],p=a[1];int n=s.length(),m=p.length();if(m>n)return "";long[] x=new long[n],xx=new long[n],y=new long[m],mask=new long[m];long z=0;for(int i=0;i<n;i++){x[i]=s.charAt(i)-96;xx[i]=x[i]*x[i];}for(int i=0;i<m;i++){char c=p.charAt(m-1-i);y[i]=c=='?'?0:c-96;mask[i]=y[i]==0?0:1;z+=y[i]*y[i];}long[] u=conv(xx,mask),v=conv(x,y);StringJoiner out=new StringJoiner(" ");for(int i=0;i+m<=n;i++)if((u[i+m-1]-2*v[i+m-1]+z)%M==0)out.add(""+i);return out.toString();}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
