import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Kasai — qo‘shni suffikslar LCP massivi
// Kirish/chiqish: s → n−1 ta LCP (keyingi qo‘shni bilan)
// Murakkablik: O(n log² n) jami, Kasai O(n); O(n) xotira
public class Main {
    // Ikkilantirish va juft ranklarni saralash, O(n log² n).
    static int[] suffixArray(String s){
        int n=s.length();Integer[] sa=new Integer[n];int[] rank=new int[n];for(int i=0;i<n;i++){sa[i]=i;rank[i]=s.charAt(i);}
        for(int k=1;k<n;k*=2){final int step=k;final int[] r=rank;
            Arrays.sort(sa,(i,j)->{int d=Integer.compare(r[i],r[j]);return d!=0?d:Integer.compare(i+step<n?r[i+step]:-1,j+step<n?r[j+step]:-1);});
            int[] nr=new int[n];for(int j=1;j<n;j++){int i=sa[j],h=sa[j-1];nr[i]=nr[h]+((r[i]!=r[h]||(i+k<n?r[i+k]:-1)!=(h+k<n?r[h+k]:-1))?1:0);}
            rank=nr;if(rank[sa[n-1]]==n-1)break;
        }return Arrays.stream(sa).mapToInt(Integer::intValue).toArray();
    }
    // Kasai, qo‘shni suffikslar LCP massivi. O(n).
    static int[] lcpArray(String s,int[] sa){
        int n=s.length(),h=0;int[] rank=new int[n],lcp=new int[Math.max(0,n-1)];for(int j=0;j<n;j++)rank[sa[j]]=j;
        for(int i=0;i<n;i++){int j=rank[i];if(j==n-1){h=0;continue;}int k=sa[j+1];while(i+h<n&&k+h<n&&s.charAt(i+h)==s.charAt(k+h))h++;lcp[j]=h;h=Math.max(0,h-1);}
        return lcp;
    }

    // Kirish: bitta satr. Chiqish: qo‘shni LCP qiymatlari. Kasai O(n).
    static String solve(String[] a) {
        String s = a[0];
        int[] lcp = lcpArray(s, suffixArray(s));
        StringJoiner out = new StringJoiner(" ");
        for (int h : lcp) out.add(Integer.toString(h));
        return out.toString();
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
