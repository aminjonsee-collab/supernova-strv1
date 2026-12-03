import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

public class Main {
    // Kirish: n juft; chiqish: Catalan soni mod M. O(n^2), O(n) joy.
    static String solve(String[] a) {
        int n = Integer.parseInt(a[0]); final long M = 1_000_000_007L;
        long[] dp = new long[n+1]; dp[0] = 1;
        for (int t = 1; t <= n; t++) {
            for (int i = 0; i < t; i++) {
                // long ko‘paytma M^2 dan kichik, 64 bitga sig‘adi.
                dp[t] = (dp[t] + dp[i] * dp[t-1-i]) % M;
            }
        }
        return Long.toString(dp[n]);
    }
    // UTF-8 qatorlarini o‘qib, natijani stdout ga yozadi.
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
