import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Suffiks massiv: counting sort bilan ikkilantirish
// Kirish/chiqish: 1 satr → suffiks indekslari
// Murakkablik: O(n log n) vaqt, O(n) xotira
// NUL sentinel kirishda bo‘lmasligi kerak; boshlang‘ich saralash O(n log n).
public class Main {
    static String solve(String[] a){
        String s=a[0]+"\0";int n=s.length();Integer[] idx=new Integer[n];for(int i=0;i<n;i++)idx[i]=i;Arrays.sort(idx,Comparator.comparingInt(s::charAt));
        int[] p=Arrays.stream(idx).mapToInt(Integer::intValue).toArray(),c=new int[n];for(int i=1;i<n;i++)c[p[i]]=c[p[i-1]]+(s.charAt(p[i])!=s.charAt(p[i-1])?1:0);
        for(int k=1;k<n;k*=2){int[] shifted=new int[n],cnt=new int[n],pos=new int[n];
            for(int i=0;i<n;i++){shifted[i]=(p[i]-k+n)%n;cnt[c[shifted[i]]]++;}
            for(int i=1;i<n;i++)pos[i]=pos[i-1]+cnt[i-1];
            for(int i:shifted)p[pos[c[i]]++]=i;
            int[] nc=new int[n];for(int j=1;j<n;j++){int x=p[j],y=p[j-1];nc[x]=nc[y]+(c[x]!=c[y]||c[(x+k)%n]!=c[(y+k)%n]?1:0);}c=nc;if(c[p[n-1]]==n-1)break;
        }return join(Arrays.copyOfRange(p,1,n));
    }
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
