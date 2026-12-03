import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

public class Main {
    // Kirish: tokenlar; chiqish: yig‘indi. O(N) vaqt.
    // Kichik testlar uchun solve, real CLI uchun oqimli o‘quvchi.
    static String solve(String[] a) throws Exception {
        return sum(new BufferedReader(new StringReader(String.join("\n", a))));
    }
    // Keyingi tokenni topadi; bo‘sh qatorlarni o‘tkazadi.
    static String next(BufferedReader br, StringTokenizer[] holder) throws IOException {
        while (holder[0] == null || !holder[0].hasMoreTokens()) {
            String line = br.readLine();
            if (line == null) throw new EOFException();
            holder[0] = new StringTokenizer(line);
        }
        return holder[0].nextToken();
    }
    // n sonni o‘qib long yig‘indini qaytaradi; qator chegarasi muhim emas.
    static String sum(BufferedReader br) throws IOException {
        StringTokenizer[] holder = new StringTokenizer[1];
        int n = Integer.parseInt(next(br, holder));
        long total = 0;
        for (int i = 0; i < n; i++) total += Long.parseLong(next(br, holder));
        return Long.toString(total);
    }
    // UTF-8 qatorlarini o‘qib, natijani stdout ga yozadi.
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(sum(br));
    }
}
