# Worked solution — Wrapper classes and generics

[← Practice](practice.md) · [← Chapter](README.md)

Write a generic method display that takes any reference type and prints it. Call it with a name and a mark.

**Source:** [GenericDisplay.java](solutions/GenericDisplay.java)

#### GenericDisplay.java

```java
public class GenericDisplay {
    static <T> void display(T value) {
        System.out.println(value);
    }
    public static void main(String[] args) {
        display("Anu");
        display(88);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/GenericDisplay.java
java -cp out GenericDisplay
```

**Output:**

```text
Anu
88
```

The compiler infers the type for each call. The numeric literal is boxed into Integer.

Now return to the challenge and try it independently.
