import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Hash orqali palindrom so‘rovlari
// Kirish/chiqish: s; q; q ta l r → [l,r) palindrommi? YES/NO
// Murakkablik: O(n+q) vaqt, O(n) xotira (ehtimoliy)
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
        String s=a[0];int n=s.length();long[][][] h=build(s),g=build(new StringBuilder(s).reverse().toString());StringJoiner out=new StringJoiner("\n");
        for(int i=2;i<2+Integer.parseInt(a[1]);i++){String[] v=a[i].split(" ");int l=Integer.parseInt(v[0]),r=Integer.parseInt(v[1]);out.add(Arrays.equals(get(h,l,r),get(g,n-r,n-l))?"YES":"NO");}
        return out.toString();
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
