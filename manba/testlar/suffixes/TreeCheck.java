import java.util.*;
// Kichik satrlarda Java Ukkonen strukturasi mustaqil suffikslar bilan tekshiriladi.
public class TreeCheck {
    static void check(boolean b){if(!b)throw new AssertionError();}
    static void visit(Main.Tree t,int v,String p,String[] labels,List<String> leaves){
        check(labels[v]==null);labels[v]=p;int children=0;
        for(int c=0;c<27;c++)if(t.go[v][c]!=0){children++;int u=t.go[v][c],r=t.end[u]<0?t.s.length()-1:t.end[u];check(0<=t.start[u]&&t.start[u]<=r&&r<t.s.length());check(t.code(t.s.charAt(t.start[u]))==c);visit(t,u,p+t.s.substring(t.start[u],r+1),labels,leaves);}
        if(children==0)leaves.add(p);else if(v!=0)check(children>=2);
    }
    static void test(String s){Main.Tree t=new Main.Tree(s);String[] labels=new String[t.size];List<String> leaves=new ArrayList<>(),want=new ArrayList<>();visit(t,0,"",labels,leaves);for(int i=0;i<t.s.length();i++)want.add(t.s.substring(i));Collections.sort(leaves);Collections.sort(want);check(leaves.equals(want));for(int v=1;v<t.size;v++){check(labels[v]!=null);boolean inner=false;for(int u:t.go[v])inner|=u!=0;if(inner)check(labels[t.link[v]].equals(labels[v].substring(1)));}check(t.size<=(t.s.length()==1?2:2*t.s.length()-1));}
    public static void main(String[] args){int count=0;for(int n=0;n<=8;n++)for(int m=0;m<(1<<n);m++){StringBuilder s=new StringBuilder();for(int i=0;i<n;i++)s.append((m>>i&1)==0?'a':'b');test(s.toString());count++;}Random r=new Random(45);for(int k=0;k<100;k++){StringBuilder s=new StringBuilder();int n=1+r.nextInt(39);for(int i=0;i<n;i++)s.append((char)('a'+r.nextInt(4)));test(s.toString());}System.out.println("PASS exhaustive="+count+", random=100");}
}
