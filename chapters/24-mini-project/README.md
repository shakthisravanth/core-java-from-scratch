# 24. Mini project: Student Registry

[← Previous](../23-iterate-and-sort/README.md) · [All chapters](../../README.md) · [Next →](../../QUICK_REFERENCE.md)

**Your goal** — Design a registry with separate rules for identity, attendance and ranking.

## The problem

You now know how to write small programs, make objects and choose collections. Let's combine those ideas. A training center wants to manage student registrations, look students up by roll number, count attendance and display students sorted by marks. We can build the first version without a database or a frontend.

### Think through the requirement before coding

1. Student has a roll number, name and marks: use a class to represent one student.
2. Every roll number must be unique: use a `Map<Integer, Learner>`.
3. Attendance should not count the same roll number twice: use a `Set<Integer>`.
4. When we need to sort students, create an ArrayList from the map's values.
5. Use a Comparator to display highest marks first.

We separate registration, lookup and reporting into methods instead of placing all behavior inside main. The program is intentionally in-memory: data disappears when it closes. Once you understand this version you can add a Scanner menu, validation, file storage or a database later.

Read one method at a time. Do not attempt to memorise the entire program. Trace how the sample data passes through the registry and then try adding a fourth student.

---

## How do you know the registry is correct?

Write three rules before adding the menu. Each roll number identifies one learner. Each registered learner can contribute at most one attendance record. Viewing a ranking must preserve registration order for later reports.

A map supports direct lookup by roll number. A set records which registered IDs have appeared. A list copied from the map values can be sorted without changing the map. Check the registry after every failed operation. A duplicate registration must leave the original marks intact and an unknown attendance request must leave the count unchanged.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/24-mini-project`, use the shorter commands under **Run it**.

### Example 1: StudentRegistry

[StudentRegistry.java](examples/StudentRegistry.java)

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

<!-- course-visual:start -->
**Predict before watching.** Does a second attendance mark increase the count?

[**Play StudentRegistry.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#StudentRegistry)

<details>
<summary>Watch the repeating diagram</summary>

![Three learners register, duplicate roll 101 is rejected, two unique attendances remain, and the rank list is Ravi, Meera, Anu.](../../assets/diagrams/24-mini-project.svg)

Three learners register, duplicate roll 101 is rejected, two unique attendances remain, and the rank list is Ravi, Meera, Anu.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Validate the Learner and register key 101 with Anu, 78.
2. Register a second Learner, keyed by roll 102.
3. Register Meera at key 103.
4. Find roll 102 in the map and return its Learner.
5. The second attempt to register roll 101 returns false; the map is unchanged.
6. The caller prints the false return value of the repeat registration.
7. 101 is registered, so add it to the attendance set.
8. 102 is also registered and becomes the second unique attendee.
9. 101 is already present. The Set rejects the duplicate.
10. Only two unique roll numbers are present.
11. Copy the map values to a separate list in insertion order.
12. Sort the list copy by marks descending; the map and attendance stay unchanged.
13. Print the highest-scoring student first.
14. Print the next student: Meera.
15. Print the last ranked student: Anu.

</details>
<!-- course-visual:end -->

**Run it**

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

[CanteenFrequency.java](examples/CanteenFrequency.java)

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

<!-- course-visual-example-2:start -->
**Predict before watching.** Which drink appears more than once?

[**Play CanteenFrequency.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#CanteenFrequency)

<details>
<summary>Watch the repeating diagram</summary>

![Tea is ordered twice; Coffee and Juice once each. The report prints Tea x 2, Coffee x 1 and Juice x 1.](../../assets/diagrams/24-mini-project-example-2.svg)

Tea is ordered twice; Coffee and Juice once each. The report prints Tea x 2, Coffee x 1 and Juice x 1.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Read Tea. The absent count defaults to zero; store 1.
2. Read Coffee and create its count of 1.
3. Tea appears a second time. Update its existing count to 2.
4. Juice is new, so create its count of 1.
5. Report Tea and its total count.
6. Print Coffee's frequency next.
7. Print Juice's frequency to complete the report.

</details>
<!-- course-visual-example-2:end -->

**Run it**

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

## Debug it

What happens if the menu constructs a new registry on every iteration?

<details>
<summary>Check your reasoning</summary>

Each choice starts with an empty registry. Construct it once before the loop and pass it to the handlers.

</details>

### A common mistake

Do not use a `Set<Learner>` for uniqueness unless equality matches your definition of a student. Here, a Map keyed by roll number directly expresses the rule. Keep the data private and expose specific operations rather than exposing mutable internal collections.

### Build the menu one choice at a time

1. Start a loop with a single Registry created before the loop. Implement exit first.
2. Add registration. Check that marks are between 0 and 100 before creating a Learner. Reject a duplicate roll number.
3. Use find for search. Check for a missing learner before printing details.
4. Look up the learner before calling markPresent so you can distinguish an unknown ID from repeated attendance.
5. Print rankedStudents. The expression `Learner::getMarks` asks each learner for its marks, just like `learner -> learner.getMarks()`. Reversing the comparison puts high scores first.

Try registering 101 twice, marking 101 twice and searching for 999. Expect one registration, one attendance record and an unknown-ID message. Enter a word at the menu and verify that the next valid choice still works.

## Try it and check

Use a sample menu script to test recovery. Register roll 101 twice, look up 999, register 102 with the same marks as 101, and mark 101 present twice. The duplicate registration and second attendance leave their counts unchanged. Search reports that 999 is missing. For equal marks, use increasing roll number as the tie rule in your menu project. Type an invalid choice before a valid one and check that the menu continues.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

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

[← Previous](../23-iterate-and-sort/README.md) · [All chapters](../../README.md) · [Next →](../../QUICK_REFERENCE.md)
