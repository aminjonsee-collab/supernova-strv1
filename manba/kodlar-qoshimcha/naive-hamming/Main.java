import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Hamming masofasi bilan sodda qidiruv
// s; p; k → ko‘pi bilan k farqli indekslar
// O(nm) vaqt, O(k_natija) natija xotirasi
public class Main {
    static String solve(String[] a) {
        String s=a[0],p=a[1]; int k=Integer.parseInt(a[2]); StringJoiner ans=new StringJoiner(" ");
        for(int i=0;i+p.length()<=s.length();i++) {
            int diff=0;
            for(int j=0;j<p.length();j++) {
                if(s.charAt(i+j)!=p.charAt(j)) diff++;
                if(diff>k) break; // Chegaradan oshgan farqlar kamaymaydi.
            }
            if(diff<=k) ans.add(""+i);
        }
        return ans.toString();
    }
    public static void main(String[] args) throws Exception {
        // UTF-8 qatorlarini o‘qib, solve natijasini chiqaramiz.
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
