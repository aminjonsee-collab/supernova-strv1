import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Duval bilan minimal siklik siljish; O(n) vaqt, O(n) xotira (ikki nusxa)
public class Main {
    static String solve(String[] a) {
        String s=a[0], t=s+s; int n=s.length(),i=0,ans=0;
        while(i<n) {
            ans=i; int j=i+1,k=i;
            while(j<2*n && t.charAt(k)<=t.charAt(j)) {
                if(t.charAt(k)<t.charAt(j)) k=i; else k++;
                j++;
            }
            int d=j-k; // Lyndon blok uzunligi.
            while(i<=k) i+=d;
        }
        return t.substring(ans,ans+n);
    }

    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String s = br.readLine();
        System.out.println(solve(new String[]{s == null ? "" : s}));
    }
}
