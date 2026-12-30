import java.util.HashMap;
import java.util.Map;

public class RollNumberDirectory {
    public static void main(String[] args) {
        Map<Integer, String> students = new HashMap<>();
        students.put(101, "Anu");
        students.put(102, "Ravi");
        students.put(102, "Ravindra");
        System.out.println(students.get(101));
        System.out.println(students.get(102));
        System.out.println(students.containsKey(105));
        System.out.println(students.size());
    }
}
