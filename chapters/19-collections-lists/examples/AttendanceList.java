import java.util.ArrayList;
import java.util.List;

public class AttendanceList {
    public static void main(String[] args) {
        List<String> students = new ArrayList<>();
        students.add("Anu");
        students.add("Ravi");
        students.add("Meera");
        students.add(1, "Priya");
        students.set(0, "Ananya");
        students.remove("Ravi");
        System.out.println(students);
        System.out.println("First: " + students.get(0));
        System.out.println("Count: " + students.size());
    }
}
