import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Satrlarda Mo algoritmi: turli belgilar soni
// Kirish/chiqish: s; q; q ta l r [l,r) → turli belgilar soni
// Murakkablik: O((n+q) sqrt(n)+q log q) vaqt, O(q+26) xotira
// Bu vazifa uchun prefiks sanash samaraliroq; Mo algoritmini o‘rgatish uchun tanlangan.
public class Main {
    static String solve(String[] a){String s=a[0];int q=Integer.parseInt(a[1]),b=Math.max(1,(int)Math.sqrt(s.length()));int[][] qs=new int[q][3];for(int i=0;i<q;i++){String[] t=a[i+2].split(" ");qs[i]=new int[]{Integer.parseInt(t[0]),Integer.parseInt(t[1]),i};}Arrays.sort(qs,(x,y)->{int c=Integer.compare(x[0]/b,y[0]/b);return c!=0?c:((x[0]/b)%2==0?Integer.compare(x[1],y[1]):Integer.compare(y[1],x[1]));});int[] cnt=new int[26],ans=new int[q];int l=0,r=0,d=0;for(int[] t:qs){while(l>t[0]){if(cnt[s.charAt(--l)-'a']++==0)d++;}while(r<t[1]){if(cnt[s.charAt(r++)-'a']++==0)d++;}while(l<t[0]){if(--cnt[s.charAt(l++)-'a']==0)d--;}while(r>t[1]){if(--cnt[s.charAt(--r)-'a']==0)d--;}ans[t[2]]=d;}StringJoiner out=new StringJoiner("\n");for(int x:ans)out.add(""+x);return out.toString();}
    // Kiritish bloki: qatorlarni UTF-8 da, bo‘sh satrlarni saqlab o‘qiymiz. O(k).
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String[] a = br.lines().toArray(String[]::new);
        System.out.println(solve(a));
    }
    // Massivni bo‘shliq bilan ajratilgan matnga aylantiradi, O(n).
    static String join(int[] a) { StringJoiner j=new StringJoiner(" "); for(int x:a) j.add(""+x); return j.toString(); }
}
