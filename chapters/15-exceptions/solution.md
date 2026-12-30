# Worked solution — Exception handling

[← Practice](practice.md) · [← Chapter](README.md)

Convert the text abc into an int with Integer.parseInt; handle the exception and print Invalid number.

**Source:** [NumberInput.java](solutions/NumberInput.java)

#### NumberInput.java

```java
public class NumberInput {
    public static void main(String[] args) {
        try {
            int value = Integer.parseInt("abc");
            System.out.println(value);
        } catch (NumberFormatException e) {
            System.out.println("Invalid number");
        }
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/NumberInput.java
java -cp out NumberInput
```

**Output:**

```text
Invalid number
```

NumberFormatException indicates that the text cannot be parsed as an integer.

Now return to the challenge and try it independently.
