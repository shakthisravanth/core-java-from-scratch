import java.util.ArrayDeque;
import java.util.Queue;

public class PrintQueue {
    public static void main(String[] args) {
        Queue<String> jobs = new ArrayDeque<>();
        jobs.offer("Report");
        jobs.offer("Resume");
        jobs.offer("Invoice");
        while (!jobs.isEmpty()) {
            System.out.println("Printing " + jobs.poll());
        }
    }
}
