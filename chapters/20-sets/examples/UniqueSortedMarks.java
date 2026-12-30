import java.util.HashSet;
import java.util.TreeSet;
import java.util.Set;

public class UniqueSortedMarks {
    public static void main(String[] args) {
        Set<Integer> seen = new HashSet<>();
        seen.add(80);
        seen.add(60);
        seen.add(80);
        System.out.println(seen.contains(60));
        System.out.println(seen.size());
        Set<Integer> sorted = new TreeSet<>(seen);
        sorted.add(70);
        System.out.println(sorted);
    }
}
