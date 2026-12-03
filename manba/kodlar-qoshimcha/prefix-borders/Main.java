import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Barcha xos chegaralar
// s → o‘sish tartibida xos musbat chegara uzunliklari
// O(n) vaqt va xotira
public class Main {
    static String solve(String[] a) {
        String s=a[0]; int n=s.length(); int[] pi=new int[n];
        for(int i=1;i<n;i++) {int j=pi[i-1];while(j>0&&s.charAt(i)!=s.charAt(j))j=pi[j-1];if(s.charAt(i)==s.charAt(j))j++;pi[i]=j;}
        ArrayList<Integer> ans=new ArrayList<>();
        for(int j=n==0?0:pi[n-1];j>0;j=pi[j-1])ans.add(j);
        Collections.reverse(ans);StringJoiner out=new StringJoiner(" ");for(int j:ans)out.add(""+j);return out.toString();
    }
    public static void main(String[] args) throws Exception {
        // UTF-8 qatorlarini o‘qib, solve natijasini chiqaramiz.
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
