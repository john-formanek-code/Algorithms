import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.Test;

public class MatrixMulTest {
    @Test void small() {
        double[][] A = {{1,2},{3,4}};
        double[][] B = {{5,6},{7,8}};
        double[][] ref = {{19,22},{43,50}};
        assertTrue(eq(MatrixMul.multiplyBasic(A,B), ref));
        assertTrue(eq(MatrixMul.multiplyBlocked(A,B,1), ref));
    }

    private static boolean eq(double[][] X, double[][] Y) {
        if (X.length != Y.length) return false;
        for (int i=0;i<X.length;i++){
            if (X[i].length != Y[i].length) return false;
            for (int j=0;j<X[i].length;j++){
                if (Math.abs(X[i][j]-Y[i][j])>1e-9) return false;
            }
        }
        return true;
    }
}
