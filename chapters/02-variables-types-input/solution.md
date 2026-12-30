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
        String name = sc.nextLine();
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
Meera is 19 years old.
```

Store the text and whole number separately; + joins them into a String.

Now return to the challenge and try it independently.
