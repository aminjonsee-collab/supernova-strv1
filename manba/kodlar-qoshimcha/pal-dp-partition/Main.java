import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Minimal palindromik bo‘laklar
// Kirish/chiqish: Bir qator a–z satr → palindromik bo‘laklarning minimal soni; bo‘sh satrga 0.
// Murakkablik: O(n²) vaqt, O(n) yordamchi xotira
public class Main {
    // solve: kirish qatorlaridan javob satrini hisoblaydi.
    static String solve(String[] a) {
        String s=a[0];int n=s.length();int[] dp=new int[n+1];
        for(int i=0;i<=n;i++)dp[i]=i;
        for(int c=0;c<2*n-1;c++) {
            int l=c/2,r=(c+1)/2;
            while(l>=0 && r<n && s.charAt(l)==s.charAt(r)) {
                // dp[l] yakuniy, chunki s[:l] ichidagi markazlar avval ko‘rilgan.
                dp[r+1]=Math.min(dp[r+1],dp[l]+1);l--;r++;
            }
        }
        return Integer.toString(dp[n]);
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
