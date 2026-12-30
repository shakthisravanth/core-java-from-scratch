# Worked solution — Loops: repeating work without repeating code

[← Practice](practice.md) · [← Chapter](README.md)

Add the numbers from 1 to 5 using a loop. Do not hard-code 15.

**Source:** [TotalNumbers.java](solutions/TotalNumbers.java)

#### TotalNumbers.java

```java
public class TotalNumbers {
    public static void main(String[] args) {
        int sum = 0;
        for (int i = 1; i <= 5; i++) {
            sum += i;
        }
        System.out.println(sum);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/TotalNumbers.java
java -cp out TotalNumbers
```

**Output:**

```text
15
```

sum remembers the running total. After the first iteration it is 1, then 3, 6, 10 and 15.

Now return to the challenge and try it independently.
