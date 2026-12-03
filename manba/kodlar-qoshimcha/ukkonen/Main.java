import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
public class Main {
    // Qat’iy 27 belgili alifbo uchun Ukkonen O(n) vaqt/xotira.
    static class Tree {
        String s; int[] start,end,link; int[][] go; int size=1;
        // Kirish: a–z yoki sentinel; chiqish: 0..26 indeks. O(1).
        int code(char c){return c=='$'?26:c-'a';}
        // Qirra chegaralari l,r; chiqish: yangi tugun ID. O(1).
        int node(int l,int r){int u=size++;start[u]=l;end[u]=r;return u;}
        // Kirish: sentinel bo‘lmagan satr; natija: uning to‘liq daraxti.
        Tree(String text){
            s=text+"$"; int cap=2*s.length()+1;
            start=new int[cap];end=new int[cap];link=new int[cap];go=new int[cap][27];
            // Faol nuqta va hali explicit bargga aylanmagan kengaytmalar.
            int v=0,edge=0,length=0,rem=0;
            for(int pos=0;pos<s.length();pos++){
                int c=code(s.charAt(pos)),prev=0;rem++;
                while(rem>0){
                    if(length==0)edge=pos;
                    int ch=code(s.charAt(edge)),u=go[v][ch];
                    if(u==0){
                        // Barg oxiri barcha ochiq barglar uchun umumiy pos.
                        go[v][ch]=node(pos,-1);
                        if(prev!=0){link[prev]=v;prev=0;}
                    }else{
                        int len=(end[u]==-1?pos:end[u])-start[u]+1;
                        // Skip/count: qirraning butun uzunligini birdan o‘tamiz.
                        if(length>=len){edge+=len;length-=len;v=u;continue;}
                        if(code(s.charAt(start[u]+length))==c){
                            if(prev!=0)link[prev]=v;
                            length++;break; // Qoida 3: qolgan ish keyingi fazaga.
                        }
                        // TUZOQ: eski qirraning prefiksi split ga, qoldig‘i eski bolaga.
                        int split=node(start[u],start[u]+length-1);
                        go[v][ch]=split;go[split][c]=node(pos,-1);
                        start[u]+=length;go[split][code(s.charAt(start[u]))]=u;
                        if(prev!=0)link[prev]=split;prev=split;
                    }
                    rem--; // Yangi barg bilan bitta kengaytma tugadi.
                    if(v==0&&length>0){length--;edge=pos-rem+1;}
                    else if(v!=0)v=link[v]; // Birinchi belgini tashlash.
                }
            }
        }
    }
    // Daraxtda ildizdan boshqa har tugunga aynan bitta qirra keladi.
    static String solve(String[] a) {
        return Integer.toString(new Tree(a[0]).size-1);
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
