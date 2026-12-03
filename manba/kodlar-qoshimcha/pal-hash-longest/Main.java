import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Hash va binary search orqali eng uzun palindrom
// Kirish/chiqish: Bir qator a–z satr → eng uzun palindrom; tenglikda chapdagisi. Ehtimoliy natija.
// Murakkablik: O(n log n) vaqt, O(n) yordamchi xotira
public class Main {
    // solve: kirish qatorlaridan javob satrini hisoblaydi.
    static String solve(String[] a) {
        String s=a[0],t=new StringBuilder(s).reverse().toString();int n=s.length();long[] mods={1000000007L,1000000009L};long b=911382323L;
        long[][] h=new long[2][n+1],g=new long[2][n+1],p=new long[2][n+1];
        for(int z=0;z<2;z++){long m=mods[z];p[z][0]=1;for(int i=0;i<n;i++){h[z][i+1]=(h[z][i]*b+s.charAt(i))%m;g[z][i+1]=(g[z][i]*b+t.charAt(i))%m;p[z][i+1]=p[z][i]*b%m;}}
        int start=0,size=0;
        for(int c=0;c<2*n-1;c++){
            int l=c/2,r=(c+1)/2,lo=0,hi=Math.min(l+1,n-r)+1;
            while(hi-lo>1){int k=(lo+hi)/2,x=l-k+1,y=r+k,len=y-x;boolean ok=true;
                for(int z=0;z<2;z++){long m=mods[z];long u=(h[z][y]-h[z][x]*p[z][len]%m+m)%m,v=(g[z][n-x]-g[z][n-y]*p[z][len]%m+m)%m;if(u!=v)ok=false;}
                if(ok)lo=k;else hi=k;
            }
            if(lo>0){int x=l-lo+1,len=r+lo-x;if(len>size || (len==size && x<start)){start=x;size=len;}}
        }
        return s.substring(start,start+size);
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
