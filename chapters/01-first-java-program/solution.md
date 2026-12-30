# Worked solution — Your first Java program

[← Practice](practice.md) · [← Chapter](README.md)

Create a program that displays your name and your goal on separate lines. Use the name Riya and goal Java Developer for the supplied solution.

**Source:** [MyIntroduction.java](solutions/MyIntroduction.java)

#### MyIntroduction.java

```java
public class MyIntroduction {
    public static void main(String[] args) {
        System.out.println("Name: Riya");
        System.out.println("Goal: Java Developer");
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/MyIntroduction.java
java -cp out MyIntroduction
```

**Output:**

```text
Name: Riya
Goal: Java Developer
```

Two println statements are enough. A string literal is text enclosed in double quotes.

Now return to the challenge and try it independently.
