import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Shift-And: uzun namuna va joker
// s; p (a-z, ?) → moslik indekslari
// O((n+m) ceil(m/W)) bit amallari, O(26 ceil(m/W)+k) xotira
public class Main {
    static String solve(String[] a) {
        String s=a[0],p=a[1];int m=p.length(),w=(m+63)/64;long[][] mask=new long[26][w];
        for(int j=0;j<m;j++){char c=p.charAt(j);long b=1L<<(j%64);if(c=='?'){for(int z=0;z<26;z++)mask[z][j/64]|=b;}else mask[c-'a'][j/64]|=b;}
        long[] d=new long[w];StringJoiner ans=new StringJoiner(" ");for(int i=0;i<s.length();i++){long carry=1;int c=s.charAt(i)-'a';for(int j=0;j<w;j++){long old=d[j];d[j]=((old<<1)|carry)&mask[c][j];carry=old>>>63;}if((d[(m-1)/64]&(1L<<((m-1)%64)))!=0)ans.add(""+(i-m+1));}return ans.toString();
    }
    public static void main(String[] args) throws Exception {
        // UTF-8 qatorlarini o‘qib, solve natijasini chiqaramiz.
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
