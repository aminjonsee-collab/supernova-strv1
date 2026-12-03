import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Segment daraxtida dinamik palindrom hash
// Kirish/chiqish: s; q; 1 i c yangilash, 2 l r [l,r) palindrom so‘rovi → YES/NO
// Murakkablik: O(n+q log n) vaqt, O(n) xotira (ehtimoliy)
// Bir modul; adversarial kolliziyaga kafolat yo‘q.
public class Main {
    static final long M=1000000007L,B=911382323L;
    static long[] pw;
    static long[] merge(long[] x,long[] y){return new long[]{(x[0]*pw[(int)y[2]]+y[0])%M,(y[1]*pw[(int)x[2]]+x[1])%M,x[2]+y[2]};}
    static String solve(String[] a){String s=a[0];int n=s.length(),size=1;while(size<n)size*=2;pw=new long[n+1];pw[0]=1;for(int i=0;i<n;i++)pw[i+1]=pw[i]*B%M;long[][] tr=new long[2*size][3];for(int i=0;i<n;i++)tr[size+i]=new long[]{s.charAt(i),s.charAt(i),1};for(int i=size-1;i>0;i--)tr[i]=merge(tr[2*i],tr[2*i+1]);StringJoiner out=new StringJoiner("\n");for(int z=2;z<2+Integer.parseInt(a[1]);z++){String[] t=a[z].split(" ");int i=Integer.parseInt(t[1]);if(t[0].equals("1")){i+=size;long c=t[2].charAt(0);tr[i]=new long[]{c,c,1};for(i/=2;i>0;i/=2)tr[i]=merge(tr[2*i],tr[2*i+1]);}else{int l=i+size,r=Integer.parseInt(t[2])+size;long[] left=new long[3],right=new long[3];while(l<r){if((l&1)!=0)left=merge(left,tr[l++]);if((r&1)!=0)right=merge(tr[--r],right);l/=2;r/=2;}long[] v=merge(left,right);out.add(v[0]==v[1]?"YES":"NO");}}return out.toString();}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
