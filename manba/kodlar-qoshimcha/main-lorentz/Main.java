import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Main–Lorentz — siqilgan kvadratlarni sanash; O(n log n) vaqt, O(n) yordamchi xotira
public class Main {
    static String solve(String[] a) { return Long.toString(count(a[0])); }
    // Prefiks mosligi, O(n).
    static int[] z(String s) {
        int n=s.length(),l=0,r=0; int[] a=new int[n];
        for(int i=1;i<n;i++) {
            if(i<r) a[i]=Math.min(r-i,a[i-l]);
            while(i+a[i]<n && s.charAt(a[i])==s.charAt(i+a[i])) a[i]++;
            if(i+a[i]>r) { l=i; r=i+a[i]; }
        }
        return a;
    }
    static int at(int[] a,int i) { return i>=0 && i<a.length ? a[i]:0; }
    // Kvadrat intervallar soni; natija long, chunki O(n^2) bo'lishi mumkin.
    static long count(String s) {
        int n=s.length(); if(n<2)return 0;
        int m=n/2; String u=s.substring(0,m),v=s.substring(m);
        long ans=count(u)+count(v);
        String ru=new StringBuilder(u).reverse().toString(),rv=new StringBuilder(v).reverse().toString();
        int[] z1=z(ru),z2=z(v+"#"+u),z3=z(ru+"#"+rv),z4=z(v);
        for(int c=0;c<n;c++) {
            int p,a,b,hi;
            if(c<m) {
                p=m-c; a=at(z1,p); b=at(z2,v.length()+1+c);
                hi=Math.min(p-1,a);
            } else {
                p=c-m+1; a=at(z3,n+m-c); b=at(z4,p);
                hi=Math.min(p,a);
            }
            int lo=Math.max(1,p-b);
            ans+=Math.max(0,hi-lo+1); // Har bir blokdagi startlar soni.
        }
        return ans;
    }

    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String s = br.readLine();
        System.out.println(solve(new String[]{s == null ? "" : s}));
    }
}
