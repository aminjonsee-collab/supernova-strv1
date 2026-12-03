import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Manacher bilan aniq palindrom so‘rovlari
// Kirish/chiqish: s; q; q ta l r → [l,r) palindrom bo‘lsa YES, aks holda NO (0 ≤ l ≤ r ≤ n).
// Murakkablik: O(n+q) vaqt, O(n) yordamchi xotira
public class Main {
    // solve: kirish qatorlaridan javob satrini hisoblaydi.
    static String solve(String[] a) {
        String s=a[0]; int n=s.length(); int[][] d=new int[2][n];
        for(int e=0;e<=1;e++) {
            int l=0,r=-1;
            for(int i=0;i<n;i++) {
                int k=i>r?1-e:Math.min(d[e][l+r-i+e],r-i+1);
                while(i-k-e>=0 && i+k<n && s.charAt(i-k-e)==s.charAt(i+k))k++;
                d[e][i]=k;
                if(i+k-1>r){l=i-k+1-e;r=i+k-1;}
            }
        }
        StringJoiner out=new StringJoiner("\n");
        for(int i=0;i<Integer.parseInt(a[1]);i++) {
            StringTokenizer st=new StringTokenizer(a[i+2]);int l=Integer.parseInt(st.nextToken()),r=Integer.parseInt(st.nextToken()),k=r-l;
            // Bo‘sh interval uchun massivga murojaat qilmaymiz.
            out.add(k==0 || d[1-k%2][(l+r)/2]>=(k+1)/2?"YES":"NO");
        }
        return out.toString();
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
