import java.util.ArrayDeque;
import java.util.HashSet;
import java.util.Queue;
import java.util.Set;

public class LibraryIssueQueue {
    public static void main(String[] args) {
        Queue<String> pending = new ArrayDeque<>();
        Set<String> distinct = new HashSet<>();
        pending.offer("Java");
        pending.offer("DSA");
        pending.offer("Java");

        while (!pending.isEmpty()) {
            String book = pending.poll();
            distinct.add(book);
            System.out.println("Issued: " + book);
        }
        System.out.println("Distinct titles: " + distinct.size());
    }
}
