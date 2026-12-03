import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Ikki o‘lchamli hash
// Kirish/chiqish: h w; h matn qatori; x y; x namuna qatori → moslik soni
// Murakkablik: O(hw+xy) vaqt, O(hw+xy) xotira; ehtimoliy
// Bitta modul, kolliziya ehtimoli mavjud; darsda ikki modulga kengaytirish kerak.
public class Main {
    static final long M=1000000007L,B=911382323L,C=972663749L;
    static long pow(long b,int n){long r=1;while(n-->0)r=r*b%M;return r;}
    static long[] rowhash(String s){long[] p=new long[s.length()+1];for(int i=0;i<s.length();i++)p[i+1]=(p[i]*B+s.charAt(i))%M;return p;}
    static String solve(String[] a){
        String[] d=a[0].split(" ");int h=Integer.parseInt(d[0]),w=Integer.parseInt(d[1]);d=a[h+1].split(" ");int x=Integer.parseInt(d[0]),y=Integer.parseInt(d[1]);
        if(x>h||y>w)return "0";
        long by=pow(B,y),cx=pow(C,x),target=0;
        for(int i=0;i<x;i++){long[] p=rowhash(a[h+2+i]);target=(target*C+p[y])%M;}
        long[][] rows=new long[h][w-y+1];
        for(int i=0;i<h;i++){long[] p=rowhash(a[i+1]);for(int j=0;j<=w-y;j++)rows[i][j]=(p[j+y]-p[j]*by%M+M)%M;}
        int ans=0;
        for(int j=0;j<=w-y;j++){long v=0;for(int i=0;i<h;i++){
            v=(v*C+rows[i][j])%M;if(i>=x)v=(v-rows[i-x][j]*cx%M+M)%M;if(i+1>=x&&v==target)ans++;
        }}return ""+ans;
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
