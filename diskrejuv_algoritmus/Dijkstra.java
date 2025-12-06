import java.util.*;
import java.util.function.Supplier;

public final class Dijkstra {
    public static class Edge {
        public final int to;
        public final double w;
        public Edge(int to, double w){ this.to = to; this.w = w; }
    }

    public static class Result {
        public final double[] dist;
        public final int[] parent;
        Result(double[] d, int[] p){ this.dist = d; this.parent = p; }
    }

    public static Result shortestPaths(List<List<Edge>> g, int source, Integer target) {
        int n = g.size();
        double[] dist = new double[n];
        int[] parent = new int[n];
        Arrays.fill(dist, Double.POSITIVE_INFINITY);
        Arrays.fill(parent, -1);
        dist[source] = 0.0;

        // (dist, node)
        PriorityQueue<long[]> pq = new PriorityQueue<>(Comparator.comparingDouble(a -> Double.longBitsToDouble(a[0])));
        pq.add(new long[]{Double.doubleToLongBits(0.0), source});

        while (!pq.isEmpty()) {
            long[] cur = pq.poll();
            double d = Double.longBitsToDouble(cur[0]);
            int u = (int) cur[1];
            if (d != dist[u]) continue; // stale
            if (target != null && u == target) break;
            for (Edge e : g.get(u)) {
                if (e.w < 0) throw new IllegalArgumentException("Negative edge detected");
                double nd = d + e.w;
                if (nd < dist[e.to]) {
                    dist[e.to] = nd;
                    parent[e.to] = u;
                    pq.add(new long[]{Double.doubleToLongBits(nd), e.to});
                }
            }
        }
        return new Result(dist, parent);
    }

    public static List<Integer> reconstructPath(int[] parent, int s, int t){
        ArrayList<Integer> path = new ArrayList<>();
        for (int v = t; v != -1; v = parent[v]) {
            path.add(v);
            if (v == s) break;
        }
        if (path.isEmpty() || path.get(path.size()-1) != s) return List.of();
        Collections.reverse(path);
        return path;
    }

    public static void main(String[] args) {
        int n = 4;
        List<List<Edge>> g = new ArrayList<>(n);
        for (int i=0;i<n;i++) g.add(new ArrayList<>());
        g.get(0).add(new Edge(1, 1));
        g.get(1).add(new Edge(2, 1));
        g.get(2).add(new Edge(3, 1));
        Result r = shortestPaths(g, 0, null);
        System.out.println("dist[3] = " + r.dist[3]);
        System.out.println(reconstructPath(r.parent, 0, 3));
    }
}
