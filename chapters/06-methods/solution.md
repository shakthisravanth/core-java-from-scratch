# Worked solution — Methods: break a problem into smaller tasks

[← Practice](practice.md) · [← Chapter](README.md)

Create isEven(int number) that returns true for even numbers. Call it with 12 and 7.

**Source:** [EvenCheck.java](solutions/EvenCheck.java)

#### EvenCheck.java

```java
public class EvenCheck {
    static boolean isEven(int number) {
        return number % 2 == 0;
    }

    public static void main(String[] args) {
        System.out.println(isEven(12));
        System.out.println(isEven(7));
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/EvenCheck.java
java -cp out EvenCheck
```

**Output:**

```text
true
false
```

The method returns the result of the comparison. main chooses how to display it.

Now return to the challenge and try it independently.
