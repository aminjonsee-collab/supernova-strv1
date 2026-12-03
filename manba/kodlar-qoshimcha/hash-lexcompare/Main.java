import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Hash + LCP orqali interval taqqoslash
// s; q; l r x y → -1/0/1
// O(n+q log n) vaqt, O(n) xotira; ehtimoliy
public class Main {
    static final long[] MOD={1000000007L,1000000009L};static final long B=911382323L;
    static boolean eq(long[][] h,long[][] p,int x,int y,int k){for(int a=0;a<2;a++){long m=MOD[a];long u=(h[a][x+k]-h[a][x]*p[a][k]%m+m)%m,v=(h[a][y+k]-h[a][y]*p[a][k]%m+m)%m;if(u!=v)return false;}return true;}
    static String solve(String[] a) {
        String s=a[0];int n=s.length();long[][] h=new long[2][n+1],p=new long[2][n+1];for(int d=0;d<2;d++){p[d][0]=1;for(int i=0;i<n;i++){h[d][i+1]=(h[d][i]*B+s.charAt(i))%MOD[d];p[d][i+1]=p[d][i]*B%MOD[d];}}
        StringJoiner out=new StringJoiner("\n");for(int i=0;i<Integer.parseInt(a[1]);i++){StringTokenizer t=new StringTokenizer(a[i+2]);int l=Integer.parseInt(t.nextToken()),r=Integer.parseInt(t.nextToken()),x=Integer.parseInt(t.nextToken()),y=Integer.parseInt(t.nextToken()),lo=0,hi=Math.min(r-l,y-x)+1;while(hi-lo>1){int k=(lo+hi)/2;if(eq(h,p,l,x,k))lo=k;else hi=k;}out.add(""+(lo==Math.min(r-l,y-x)?Integer.compare(r-l,y-x):Integer.signum(Character.compare(s.charAt(l+lo),s.charAt(x+lo)))));}return out.toString();
    }
    public static void main(String[] args) throws Exception {
        // UTF-8 qatorlarini o‘qib, solve natijasini chiqaramiz.
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
