import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;

class Learner {
    private final int rollNo;
    private final String name;
    private final int marks;

    Learner(int rollNo, String name, int marks) {
        if (marks < 0 || marks > 100) {
            throw new IllegalArgumentException("Marks must be 0 to 100");
        }
        this.rollNo = rollNo;
        this.name = name;
        this.marks = marks;
    }
    int getRollNo() { return rollNo; }
    int getMarks() { return marks; }
    @Override
    public String toString() {
        return rollNo + " - " + name + " - " + marks;
    }
}

class Registry {
    private final Map<Integer, Learner> students = new LinkedHashMap<>();
    private final Set<Integer> attendance = new HashSet<>();

    boolean register(Learner student) {
        if (students.containsKey(student.getRollNo())) return false;
        students.put(student.getRollNo(), student);
        return true;
    }

    Learner find(int rollNo) {
        return students.get(rollNo);
    }

    boolean markPresent(int rollNo) {
        return students.containsKey(rollNo) && attendance.add(rollNo);
    }

    int presentCount() {
        return attendance.size();
    }

    List<Learner> rankedStudents() {
        List<Learner> result = new ArrayList<>(students.values());
        result.sort(Comparator.comparingInt(Learner::getMarks).reversed());
        return result;
    }
}

public class StudentRegistry {
    public static void main(String[] args) {
        Registry registry = new Registry();
        registry.register(new Learner(101, "Anu", 78));
        registry.register(new Learner(102, "Ravi", 92));
        registry.register(new Learner(103, "Meera", 85));

        System.out.println("Find: " + registry.find(102));
        System.out.println("Registered again: "
                + registry.register(new Learner(101, "Anu", 78)));

        registry.markPresent(101);
        registry.markPresent(102);
        registry.markPresent(101);
        System.out.println("Present: " + registry.presentCount());

        for (Learner student : registry.rankedStudents()) {
            System.out.println(student);
        }
    }
}
