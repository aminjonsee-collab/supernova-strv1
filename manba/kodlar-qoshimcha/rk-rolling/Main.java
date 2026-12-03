import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Rabin–Karp: bitta siljuvchi hash va aniq tasdiq
// s; p → moslik indekslari
// O(n+m+hm) vaqt, O(k) natija xotirasi; h hash nomzodlari
public class Main {
    static String solve(String[] a) {
        String s=a[0],p=a[1];int n=s.length(),m=p.length();long M=1000000007L,B=911382323L,power=1,h=0,t=0;if(m>n)return "";
        for(int j=0;j<m;j++){if(j>0)power=power*B%M;h=(h*B+s.charAt(j))%M;t=(t*B+p.charAt(j))%M;}
        StringJoiner ans=new StringJoiner(" ");for(int i=0;i+m<=n;i++){if(h==t&&s.startsWith(p,i))ans.add(""+i);if(i+m<n){h=(h-s.charAt(i)*power%M+M)%M;h=(h*B+s.charAt(i+m))%M;}}
        return ans.toString();
    }
    public static void main(String[] args) throws Exception {
        // UTF-8 qatorlarini o‘qib, solve natijasini chiqaramiz.
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
