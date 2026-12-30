# Worked solution — Variables, data types and user input

[← Practice](practice.md) · [← Chapter](README.md)

Read a student's name (one full line), then age (a whole number). Print both in a friendly sentence. Use Meera and 19.

**Source:** [StudentInput.java](solutions/StudentInput.java)

#### StudentInput.java

```java
import java.util.Scanner;

public class StudentInput {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter name: ");
        String name = sc.nextLine();
        System.out.print("Enter age: ");
        if (!sc.hasNextInt()) {
            System.out.println("Please enter a whole number.");
            sc.close();
            return;
        }
        int age = sc.nextInt();
        System.out.println(name + " is " + age + " years old.");
        sc.close();
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/StudentInput.java
java -cp out StudentInput
```

**Input:**

```text
Meera
19
```

**Output:**

```text
Enter name: Enter age: Meera is 19 years old.
```

The prompts tell the student what to enter. Store the name and age separately; + joins them into a String. hasNextInt checks the age before nextInt reads it. Invalid numeric input produces a friendly message and stops the program. The output block shows program output only; an interactive terminal also shows your typed input.

Now return to the challenge and try it independently.
