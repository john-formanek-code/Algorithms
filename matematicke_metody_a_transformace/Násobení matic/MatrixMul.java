import java.util.Arrays;

public final class MatrixMul {
    public static double[][] multiplyBasic(double[][] A, double[][] B) {
        int m = A.length;
        int k = (m == 0) ? 0 : A[0].length;
        int k2 = B.length;
        int n = (k2 == 0) ? 0 : B[0].length;
        if (k != k2) throw new IllegalArgumentException(
            "Incompatible shapes: " + m + "x" + k + " * " + k2 + "x" + n);
        double[][] C = new double[m][n];
        for (int i = 0; i < m; i++) {
            double[] Ai = A[i];
            double[] Ci = C[i];
            for (int t = 0; t < k; t++) {
                double a = Ai[t];
                double[] Bt = B[t];
                for (int j = 0; j < n; j++) {
                    Ci[j] += a * Bt[j];
                }
            }
        }
        return C;
    }

    public static double[][] multiplyBlocked(double[][] A, double[][] B, int bs) {
        int m = A.length;
        int k = (m == 0) ? 0 : A[0].length;
        int k2 = B.length;
        int n = (k2 == 0) ? 0 : B[0].length;
        if (k != k2) throw new IllegalArgumentException("Incompatible shapes");
        double[][] C = new double[m][n];
        for (int ii = 0; ii < m; ii += bs) {
            for (int tt = 0; tt < k; tt += bs) {
                for (int jj = 0; jj < n; jj += bs) {
                    int iMax = Math.min(ii + bs, m);
                    int tMax = Math.min(tt + bs, k);
                    int jMax = Math.min(jj + bs, n);
                    for (int i = ii; i < iMax; i++) {
                        double[] Ai = A[i];
                        double[] Ci = C[i];
                        for (int t = tt; t < tMax; t++) {
                            double a = Ai[t];
                            double[] Bt = B[t];
                            for (int j = jj; j < jMax; j++) {
                                Ci[j] += a * Bt[j];
                            }
                        }
                    }
                }
            }
        }
        return C;
    }

    public static void main(String[] args) {
        double[][] A = {{1,2},{3,4}};
        double[][] B = {{5,6},{7,8}};
        double[][] C = multiplyBasic(A, B);
        System.out.println(Arrays.deepToString(C));
    }
}
