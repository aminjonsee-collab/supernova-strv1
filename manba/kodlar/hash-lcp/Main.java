import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Hash va binary search: LCP
// Kirish/chiqish: s; q; q ta i j → suffikslar LCP uzunligi
// Murakkablik: O(n+q log n) vaqt, O(n) xotira (ehtimoliy)
// 
public class Main {
    static final long[] MODS={1000000007L,1000000009L}; static final long B=911382323L;
    // h va p ni quradi; long ko‘paytmasi bu modullar uchun xavfsiz. O(n).
    static long[][][] build(String s){
        int n=s.length();long[][] h=new long[2][n+1],p=new long[2][n+1];
        for(int k=0;k<2;k++){p[k][0]=1;for(int i=0;i<n;i++){
            h[k][i+1]=(h[k][i]*B+s.charAt(i))%MODS[k];p[k][i+1]=p[k][i]*B%MODS[k];
        }}return new long[][][]{h,p};
    }
    // [l,r) hash; Java manfiy qoldig‘ini normallashtiramiz. O(1).
    static long[] get(long[][][] hp,int l,int r){
        long[] ans=new long[2];for(int k=0;k<2;k++)ans[k]=(hp[0][k][r]-hp[0][k][l]*hp[1][k][r-l]%MODS[k]+MODS[k])%MODS[k];return ans;
    }

    static String solve(String[] a){
        int n=a[0].length();long[][][] hp=build(a[0]);StringJoiner out=new StringJoiner("\n");
        for(int z=2;z<2+Integer.parseInt(a[1]);z++){
            String[] v=a[z].split(" ");int i=Integer.parseInt(v[0]),j=Integer.parseInt(v[1]),lo=0,hi=n-Math.max(i,j)+1;
            while(hi-lo>1){int m=(lo+hi)/2;if(Arrays.equals(get(hp,i,i+m),get(hp,j,j+m)))lo=m;else hi=m;}
            out.add(""+lo);
        }return out.toString();
    }
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
