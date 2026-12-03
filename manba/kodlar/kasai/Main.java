import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

// Kasai va Sparse Table: suffiks LCP so‘rovlari
// Kirish/chiqish: s; q; q ta i j (0-indeks) → LCP uzunligi
// Murakkablik: O(n log² n+q) vaqt, O(n log n) xotira
// 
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

    static String solve(String[] a){
        String s=a[0];int n=s.length();int[] sa=suffixArray(s),rank=new int[n];for(int j=0;j<n;j++)rank[sa[j]]=j;
        ArrayList<int[]> st=new ArrayList<>();st.add(lcpArray(s,sa));for(int k=1;2*k<=n-1;k*=2){int[] p=st.get(st.size()-1),v=new int[n-2*k];for(int i=0;i<v.length;i++)v[i]=Math.min(p[i],p[i+k]);st.add(v);}
        StringJoiner out=new StringJoiner("\n");for(int z=2;z<2+Integer.parseInt(a[1]);z++){String[] t=a[z].split(" ");int i=Integer.parseInt(t[0]),j=Integer.parseInt(t[1]);if(i==j){out.add(""+(n-i));continue;}int l=Math.min(rank[i],rank[j]),r=Math.max(rank[i],rank[j]),k=31-Integer.numberOfLeadingZeros(r-l);out.add(""+Math.min(st.get(k)[l],st.get(k)[r-(1<<k)]));}return out.toString();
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
