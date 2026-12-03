import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
public class Main {
    static final long M1=1000000007L,M2=1000000009L,B=911382323L;
    record Node(long f1,long f2,long r1,long r2,int len) {}
    static final Node Z=new Node(0,0,0,0,0);
    // Ikki bo‘lakni tartib bilan birlashtirish, O(1).
    static Node merge(Node x,Node y,long[] p1,long[] p2){
        return new Node((x.f1*p1[y.len]+y.f1)%M1,(x.f2*p2[y.len]+y.f2)%M2,
            (y.r1*p1[x.len]+x.r1)%M1,(y.r2*p2[x.len]+x.r2)%M2,x.len+y.len);
    }
    static Node leaf(char c){long v=c-'a'+1;return new Node(v,v,v,v,1);}
    // Kirish qatorlari; har amal O(log n), umumiy xotira O(n).
    static String solve(String[] a){
        String s=a[0];int n=s.length(),size=1;
        while(size<n)size*=2;
        long[] p1=new long[n+1],p2=new long[n+1];p1[0]=p2[0]=1;
        for(int i=0;i<n;i++){p1[i+1]=p1[i]*B%M1;p2[i+1]=p2[i]*B%M2;}
        Node[] tr=new Node[2*size];Arrays.fill(tr,Z);
        for(int i=0;i<n;i++)tr[size+i]=leaf(s.charAt(i));
        for(int i=size-1;i>0;i--)tr[i]=merge(tr[2*i],tr[2*i+1],p1,p2);
        StringJoiner out=new StringJoiner("\n");
        for(int k=0;k<Integer.parseInt(a[1]);k++){
            StringTokenizer st=new StringTokenizer(a[k+2]);String op=st.nextToken();int l=Integer.parseInt(st.nextToken())+size;String y=st.nextToken();
            if(op.equals("1")){
                tr[l]=leaf(y.charAt(0));for(l/=2;l>0;l/=2)tr[l]=merge(tr[2*l],tr[2*l+1],p1,p2);
            }else{
                int r=Integer.parseInt(y)+size;Node left=Z,right=Z;
                while(l<r){
                    if((l&1)!=0)left=merge(left,tr[l++],p1,p2);
                    // TUZOQ: tartib o‘zgarmasligi kerak.
                    if((r&1)!=0)right=merge(tr[--r],right,p1,p2);
                    l/=2;r/=2;
                }
                Node v=merge(left,right,p1,p2);out.add(v.f1==v.r1&&v.f2==v.r2?"YES":"NO");
            }
        }return out.toString();
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
