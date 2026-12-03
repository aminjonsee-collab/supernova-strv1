import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Klassik Booth — failure jadvali; O(n) vaqt, O(n) xotira
public class Main {
    static String solve(String[] a) {
        String s = a[0]; int n = s.length();
        if (n == 0) return "";
        String t = s+s; int[] f = new int[2*n];
        Arrays.fill(f,-1); int k=0;
        for (int j=1;j<2*n;j++) {
            int i=f[j-k-1]; // Xos chegaraning oxirgi indeksi.
            while(i!=-1 && t.charAt(j)!=t.charAt(k+i+1)) {
                if(t.charAt(j)<t.charAt(k+i+1)) k=j-i-1;
                i=f[i]; // Qisqaroq chegara.
            }
            if(t.charAt(j)!=t.charAt(k+i+1)) {
                if(t.charAt(j)<t.charAt(k+i+1)) k=j;
                f[j-k]=-1;
            } else f[j-k]=i+1;
            // TUZOQ: erta chiqish sharti ishlatilmaydi.
        }
        return t.substring(k,k+n);
    }

    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String s = br.readLine();
        System.out.println(solve(new String[]{s == null ? "" : s}));
    }
}
