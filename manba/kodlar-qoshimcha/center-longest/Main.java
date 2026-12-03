import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
// Eng uzun palindromni markazdan topish
// Kirish/chiqish: Bir qator a–z satr → eng uzun palindrom; tenglikda eng chapdagisi. Bo‘sh satrga bo‘sh javob.
// Murakkablik: O(n²) vaqt, O(1) yordamchi xotira (javobdan tashqari)
public class Main {
    // solve: kirish qatorlaridan javob satrini hisoblaydi.
    static String solve(String[] a) {
        String s=a[0]; int start=0,size=0;
        for(int c=0;c<2*s.length()-1;c++) {
            int l=c/2,r=(c+1)/2;
            while(l>=0 && r<s.length() && s.charAt(l)==s.charAt(r)) {
                int k=r-l+1;
                // Tenglikda eng chapdagi javobni saqlash.
                if(k>size || (k==size && l<start)){start=l;size=k;}
                l--;r++;
            }
        }
        return s.substring(start,start+size);
    }
    public static void main(String[] args) throws Exception {
        BufferedReader br=new BufferedReader(new InputStreamReader(System.in,StandardCharsets.UTF_8));
        System.out.println(solve(br.lines().toArray(String[]::new)));
    }
}
