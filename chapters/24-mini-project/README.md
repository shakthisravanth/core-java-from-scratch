# 24. Mini project: Student Registry

[← Iterators, sorting and choosing a collection](../23-iterate-and-sort/README.md) · [Course index](../../README.md) · [Course review →](../../QUICK_REFERENCE.md)

## Let's understand it first

You now know how to write small programs, make objects and choose collections. Let's combine those ideas. A training center wants to manage student registrations, look students up by roll number, count attendance and display students sorted by marks. We can build the first version without a database or a frontend.

<!-- course-visual:start -->
**Predict before watching.** Does a second attendance mark increase the count?

<details>
<summary>Watch StudentRegistry.java step by step</summary>

![Three learners register, duplicate roll 101 is rejected, two unique attendances remain, and the rank list is Ravi, Meera, Anu.](../../assets/diagrams/24-mini-project.svg)

Three learners register, duplicate roll 101 is rejected, two unique attendances remain, and the rank list is Ravi, Meera, Anu.

</details>

[Open the offline player file](../../docs/index.html#StudentRegistry) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Think through the requirement before coding

1. Student has a roll number, name and marks: use a class to represent one student.
2. Every roll number must be unique: use a Map<Integer, Learner>.
3. Attendance should not count the same roll number twice: use a Set<Integer>.
4. When we need to sort students, create an ArrayList from the map's values.
5. Use a Comparator to display highest marks first.

We separate registration, lookup and reporting into methods instead of placing all behavior inside main. The program is intentionally in-memory: data disappears when it closes. Once you understand this version you can add a Scanner menu, validation, file storage or a database later.

Read one method at a time. Do not attempt to memorise the entire program. Trace how the sample data passes through the registry and then try adding a fourth student.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: StudentRegistry

**Source:** [StudentRegistry.java](examples/StudentRegistry.java)

#### StudentRegistry.java

```java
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
```

**Run from this chapter's folder:**

```bash
javac -d out examples/StudentRegistry.java
java -cp out StudentRegistry
```

**Output:**

```text
Find: 102 - Ravi - 92
Registered again: false
Present: 2
102 - Ravi - 92
103 - Meera - 85
101 - Anu - 78
```

Registration protects unique roll numbers. markPresent records only registered IDs and does not duplicate attendance. rankedStudents creates a separate list and sorts by marks descending. The method reference Learner::getMarks is shorthand for taking a learner and calling getMarks().

### Example 2: CanteenFrequency

**Source:** [CanteenFrequency.java](examples/CanteenFrequency.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which drink appears more than once?

<details>
<summary>Watch CanteenFrequency.java step by step</summary>

![Tea is ordered twice; Coffee and Juice once each. The report prints Tea x 2, Coffee x 1 and Juice x 1.](../../assets/diagrams/24-mini-project-example-2.svg)

Tea is ordered twice; Coffee and Juice once each. The report prints Tea x 2, Coffee x 1 and Juice x 1.

</details>

[Open the offline player file](../../docs/index.html#CanteenFrequency) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### CanteenFrequency.java

```java
import java.util.LinkedHashMap;
import java.util.Map;
public class CanteenFrequency {
    public static void main(String[] args) {
        String[] orders = {"Tea", "Coffee", "Tea", "Juice"};
        Map<String, Integer> counts = new LinkedHashMap<>();
        for (String order : orders) {
            counts.put(order, counts.getOrDefault(order, 0) + 1);
        }
        for (Map.Entry<String, Integer> entry : counts.entrySet()) {
            System.out.println(entry.getKey() + " x " + entry.getValue());
        }
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/CanteenFrequency.java
java -cp out CanteenFrequency
```

**Output:**

```text
Tea x 2
Coffee x 1
Juice x 1
```

This is a smaller real-world reporting module using the same collection-pattern thinking. Map stores order names and quantities.

## A common mistake

Do not use a Set<Learner> for uniqueness unless equality matches your definition of a student. Here, a Map keyed by roll number directly expresses the rule. Keep the data private and expose specific operations rather than exposing mutable internal collections.

### Build the menu one choice at a time

1. Start a loop with a single Registry created before the loop. Implement exit first.
2. Add registration. Check that marks are between 0 and 100 before creating a Learner. Reject a duplicate roll number.
3. Use find for search. Check for a missing learner before printing details.
4. Look up the learner before calling markPresent so you can distinguish an unknown ID from repeated attendance.
5. Print rankedStudents. The expression `Learner::getMarks` asks each learner for its marks, just like `learner -> learner.getMarks()`. Reversing the comparison puts high scores first.

Try registering 101 twice, marking 101 twice and searching for 999. Expect one registration, one attendance record and an unknown-ID message. Enter a word at the menu and verify that the next valid choice still works.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>Why a Map for the registry?</summary>

A unique roll number is a natural key for easy lookup.

</details>

<details>
<summary>Why create a List for ranking?</summary>

A List can be sorted without changing the registry's key-value structure.

</details>

---

[← Iterators, sorting and choosing a collection](../23-iterate-and-sort/README.md) · [Course index](../../README.md) · [Course review →](../../QUICK_REFERENCE.md)
