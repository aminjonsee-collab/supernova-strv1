import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
public class Main {
    // [L,R) oynasiga qo‘shish: eski chastota yangi juftlar soni, O(1).
    static int add(String s,int i,int[] cnt){return cnt[s.charAt(i)-'a']++;}
    // O‘chirish: yangi chastota yo‘qolgan juftlar soni, O(1).
    static int remove(String s,int i,int[] cnt){return --cnt[s.charAt(i)-'a'];}
    static String solve(String[] a){
        String s=a[0];int n=s.length(),q=Integer.parseInt(a[1]),B=Math.max(1,(int)Math.sqrt(n));
        int[][] qs=new int[q][3];
        for(int i=0;i<q;i++){StringTokenizer st=new StringTokenizer(a[i+2]);qs[i]=new int[]{Integer.parseInt(st.nextToken()),Integer.parseInt(st.nextToken()),i};}
        Arrays.sort(qs,(x,y)->{int u=x[0]/B,v=y[0]/B;if(u!=v)return Integer.compare(u,v);return u%2==0?Integer.compare(x[1],y[1]):Integer.compare(y[1],x[1]);});
        int[] cnt=new int[26];long[] ans=new long[q];int L=0,R=0;
        // TUZOQ: n(n-1)/2 int chegarasidan oshishi mumkin.
        long pairs=0;
        for(int[] t:qs){int l=t[0],r=t[1];
            while(L>l)pairs+=add(s,--L,cnt);
            while(R<r)pairs+=add(s,R++,cnt);
            while(L<l)pairs-=remove(s,L++,cnt);
            while(R>r)pairs-=remove(s,--R,cnt);
            ans[t[2]]=pairs;
        }
        StringJoiner out=new StringJoiner("\n");for(long x:ans)out.add(Long.toString(x));return out.toString();
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
