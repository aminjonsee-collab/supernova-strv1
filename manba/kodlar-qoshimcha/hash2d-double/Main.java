import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Ikki modulli matritsa hash
// h w; h qator; x y; x qator → mosliklar soni
// O(hw+xy) vaqt, O(hw+xy) xotira; ehtimoliy
public class Main {
    static long[] row(String s,long B,long M){long[] h=new long[s.length()+1];for(int i=0;i<s.length();i++)h[i+1]=(h[i]*B+s.charAt(i))%M;return h;}
    static String solve(String[] a) {
        StringTokenizer t=new StringTokenizer(a[0]);int h=Integer.parseInt(t.nextToken()),w=Integer.parseInt(t.nextToken());t=new StringTokenizer(a[h+1]);int x=Integer.parseInt(t.nextToken()),y=Integer.parseInt(t.nextToken());if(x>h||y>w)return "0";
        boolean[][] ok=new boolean[h-x+1][w-y+1];long B=911382323L,C=972663749L;long[] mods={1000000007L,1000000009L};int ans=0;
        for(int d=0;d<2;d++){long M=mods[d],by=1,cx=1,target=0;for(int i=0;i<y;i++)by=by*B%M;for(int i=0;i<x;i++){cx=cx*C%M;target=(target*C+row(a[h+2+i],B,M)[y])%M;}
            long[][] z=new long[h][w-y+1];for(int i=0;i<h;i++){long[] r=row(a[i+1],B,M);for(int j=0;j+y<=w;j++)z[i][j]=(r[j+y]-r[j]*by%M+M)%M;}
            for(int j=0;j+y<=w;j++){long v=0;for(int i=0;i<h;i++){v=(v*C+z[i][j])%M;if(i>=x)v=(v-z[i-x][j]*cx%M+M)%M;if(i+1>=x){int l=i-x+1;if(d==0)ok[l][j]=v==target;else if(ok[l][j]&&v==target)ans++;}}}}
        return ""+ans;
    }
    public static void main(String[] args) throws Exception {
        // UTF-8 qatorlarini o‘qib, solve natijasini chiqaramiz.
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
