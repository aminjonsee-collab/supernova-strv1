import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Mersenne modulli hash (2^61−1)
// s; q; q ta l r x y → YES/NO (yarim ochiq)
// O(n+q) vaqt va O(n) xotira; ehtimoliy
public class Main {
    // 122 bitli ko‘paytmaning yuqori va quyi 64 bitini ajratamiz.
    static final long M=(1L<<61)-1,B=911382323L;
    static long mul(long a,long b){long lo=a*b,hi=Math.multiplyHigh(a,b);long v=(lo&M)+(lo>>>61)+(hi<<3);v=(v&M)+(v>>>61);return v>=M?v-M:v;}
    static long get(long[] h,long[] p,int l,int r){long v=h[r]-mul(h[l],p[r-l]);return v<0?v+M:v;}
    static String solve(String[] a) {
        String s=a[0];int n=s.length();long[] h=new long[n+1],p=new long[n+1];p[0]=1;
        for(int i=0;i<n;i++){h[i+1]=(mul(h[i],B)+s.charAt(i))%M;p[i+1]=mul(p[i],B);}
        StringJoiner out=new StringJoiner("\n");for(int i=0;i<Integer.parseInt(a[1]);i++){StringTokenizer t=new StringTokenizer(a[i+2]);int l=Integer.parseInt(t.nextToken()),r=Integer.parseInt(t.nextToken()),x=Integer.parseInt(t.nextToken()),y=Integer.parseInt(t.nextToken());out.add(r-l==y-x&&get(h,p,l,r)==get(h,p,x,y)?"YES":"NO");}return out.toString();
    }
    public static void main(String[] args) throws Exception {
        // UTF-8 qatorlarini o‘qib, solve natijasini chiqaramiz.
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
