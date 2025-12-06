import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.Test;
import java.util.*;

public class DijkstraTest {
    private static List<List<Dijkstra.Edge>> lineGraph(){
        int n=4;
        var g = new ArrayList<List<Dijkstra.Edge>>(n);
        for (int i=0;i<n;i++) g.add(new ArrayList<>());
        g.get(0).add(new Dijkstra.Edge(1,1));
        g.get(1).add(new Dijkstra.Edge(2,1));
        g.get(2).add(new Dijkstra.Edge(3,1));
        return g;
    }

    @Test void basic() {
        var g = lineGraph();
        var r = Dijkstra.shortestPaths(g, 0, null);
        assertEquals(3.0, r.dist[3], 1e-9);
        assertEquals(List.of(0,1,2,3), Dijkstra.reconstructPath(r.parent, 0, 3));
    }

    @Test void unreachable() {
        var g = new ArrayList<List<Dijkstra.Edge>>();
        g.add(new ArrayList<>()); g.add(new ArrayList<>());
        var r = Dijkstra.shortestPaths(g, 0, null);
        assertTrue(Double.isInfinite(r.dist[1]));
        assertEquals(List.of(), Dijkstra.reconstructPath(r.parent, 0, 1));
    }
}
