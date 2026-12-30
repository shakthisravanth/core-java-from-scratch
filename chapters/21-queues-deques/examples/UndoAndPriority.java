import java.util.ArrayDeque;
import java.util.Deque;
import java.util.PriorityQueue;
import java.util.Queue;

public class UndoAndPriority {
    public static void main(String[] args) {
        Deque<String> actions = new ArrayDeque<>();
        actions.push("Type name");
        actions.push("Type address");
        System.out.println("Undo: " + actions.pop());
        Queue<Integer> priorities = new PriorityQueue<>();
        priorities.offer(3);
        priorities.offer(1);
        priorities.offer(2);
        while (!priorities.isEmpty()) {
            System.out.println(priorities.poll());
        }
    }
}
