import java.math.BigInteger;
import java.util.Random;
public class MersenneCheck {
 public static void main(String[] args) {
  BigInteger mod=BigInteger.ONE.shiftLeft(61).subtract(BigInteger.ONE);
  Random r=new Random(42);long m=(1L<<61)-1;
  long[] edges={0,1,2,m-1,m-2,1L<<60,(1L<<32)-1};int count=0;
  for(long a:edges)for(long b:edges){check(a,b,mod);count++;}
  for(int i=0;i<10000;i++){check((r.nextLong()>>>3)%m,(r.nextLong()>>>3)%m,mod);count++;}
  System.out.println("PASS "+count+" BigInteger modular multiplication comparisons");
 }
 static void check(long a,long b,BigInteger m){long want=BigInteger.valueOf(a).multiply(BigInteger.valueOf(b)).mod(m).longValueExact();if(Main.mul(a,b)!=want)throw new AssertionError(a+" "+b);}
}
