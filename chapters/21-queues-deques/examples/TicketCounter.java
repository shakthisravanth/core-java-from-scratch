import java.util.ArrayDeque;
import java.util.Queue;

public class TicketCounter {
    public static void main(String[] args) {
        Queue<String> waiting = new ArrayDeque<>();
        waiting.offer("Anu");
        waiting.offer("Ravi");
        waiting.offer("Meera");
        System.out.println("Next: " + waiting.peek());
        System.out.println("Served: " + waiting.poll());
        System.out.println("Next: " + waiting.peek());
    }
}
