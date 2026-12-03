import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Kompleks FFT bilan joker qidirish
// s; p (a-z, ?) → moslik indekslari
// O(N log N) vaqt, O(N) xotira; floating-point yaxlitlash xavfi
public class Main {
    static void fft(double[] a,double[] b,boolean inv){int n=a.length,j=0;for(int i=1;i<n;i++){int bit=n>>1;while((j&bit)!=0){j^=bit;bit>>=1;}j^=bit;if(i<j){double t=a[i];a[i]=a[j];a[j]=t;t=b[i];b[i]=b[j];b[j]=t;}}
        for(int k=2;k<=n;k*=2){double ang=(inv?2:-2)*Math.PI/k,cr=Math.cos(ang),ci=Math.sin(ang);for(int i=0;i<n;i+=k){double wr=1,wi=0;for(j=i;j<i+k/2;j++){int l=j+k/2;double vr=a[l]*wr-b[l]*wi,vi=a[l]*wi+b[l]*wr,ur=a[j],ui=b[j];a[j]=ur+vr;b[j]=ui+vi;a[l]=ur-vr;b[l]=ui-vi;double t=wr*cr-wi*ci;wi=wr*ci+wi*cr;wr=t;}}}if(inv)for(int i=0;i<n;i++){a[i]/=n;b[i]/=n;}}
    static long[] conv(int[] x,int[] y){int n=1;while(n<x.length+y.length-1)n*=2;double[] a=new double[n],b=new double[n],c=new double[n],d=new double[n];for(int i=0;i<x.length;i++)a[i]=x[i];for(int i=0;i<y.length;i++)c[i]=y[i];fft(a,b,false);fft(c,d,false);for(int i=0;i<n;i++){double t=a[i]*c[i]-b[i]*d[i];b[i]=a[i]*d[i]+b[i]*c[i];a[i]=t;}fft(a,b,true);long[] out=new long[n];for(int i=0;i<n;i++)out[i]=Math.round(a[i]);return out;}
    static String solve(String[] a) {
        String s=a[0],p=a[1];int n=s.length(),m=p.length();if(m>n)return "";int[] x=new int[n],xx=new int[n],y=new int[m],mask=new int[m];long z=0;for(int i=0;i<n;i++){x[i]=s.charAt(i)-96;xx[i]=x[i]*x[i];}for(int i=0;i<m;i++){char c=p.charAt(m-1-i);y[i]=c=='?'?0:c-96;mask[i]=y[i]==0?0:1;z+=(long)y[i]*y[i];}long[] u=conv(xx,mask),v=conv(x,y);StringJoiner ans=new StringJoiner(" ");for(int i=0;i+m<=n;i++)if(u[i+m-1]-2*v[i+m-1]+z==0)ans.add(""+i);return ans.toString();
    }
    public static void main(String[] args) throws Exception {
        // UTF-8 qatorlarini o‘qib, solve natijasini chiqaramiz.
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
