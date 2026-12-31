# 15. Exception handling

[← Packages, imports and access modifiers](../14-packages-access/README.md) · [Course index](../../README.md) · [Reading and writing text files →](../16-file-handling/README.md)

## Let's understand it first

Imagine an ATM where someone enters text instead of an amount. The application should not simply disappear; it should handle the problem and respond appropriately. Exceptions describe exceptional conditions during program execution.

<!-- course-visual:start -->
**Predict before watching.** What still runs after division fails?

<details>
<summary>Watch SafeDivision.java step by step</summary>

![100 / 0 does not produce a result. The error is caught, and finally prints the cleanup message.](../../assets/diagrams/15-exceptions.svg)

100 / 0 does not produce a result. The error is caught, and finally prints the cleanup message.

</details>

[Open the offline player file](../../docs/index.html#SafeDivision) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Recover from a problem deliberately

A try block contains code that may fail. A matching catch handles a specific exception. A finally block normally runs as control leaves try/catch, whether an exception occurred or not. Use it for cleanup when appropriate; try-with-resources is often better for closeable resources.

Checked exceptions (for example IOException) must be caught or declared if they can escape a method. RuntimeException subclasses such as NumberFormatException and ArithmeticException are unchecked. Many unchecked exceptions signal incorrect input or programming errors.

throw actually raises an exception. throws in a method declaration describes exceptions that may propagate to the caller. Exception handling does not eliminate the need to validate input.

Catch the most specific exception you can handle. Do not catch and silently ignore every problem.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: SafeDivision

**Source:** [SafeDivision.java](examples/SafeDivision.java)

#### SafeDivision.java

```java
public class SafeDivision {
    public static void main(String[] args) {
        int bill = 100;
        int people = 0;
        try {
            System.out.println(bill / people);
        } catch (ArithmeticException e) {
            System.out.println("People must be greater than zero.");
        } finally {
            System.out.println("Calculation finished.");
        }
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/SafeDivision.java
java -cp out SafeDivision
```

**Output:**

```text
People must be greater than zero.
Calculation finished.
```

Integer division by zero raises ArithmeticException. Java skips the print operation, enters catch, and then executes finally. Always validate the divisor in real application logic.

### Example 2: AgeValidation

**Source:** [AgeValidation.java](examples/AgeValidation.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which call reaches the normal output?

<details>
<summary>Watch AgeValidation.java step by step</summary>

![register(15) throws IllegalArgumentException. main catches and prints the message; register(20) prints Registered.](../../assets/diagrams/15-exceptions-example-2.svg)

register(15) throws IllegalArgumentException. main catches and prints the message; register(20) prints Registered.

</details>

[Open the offline player file](../../docs/index.html#AgeValidation) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### AgeValidation.java

```java
public class AgeValidation {
    static void register(int age) {
        if (age < 18) {
            throw new IllegalArgumentException("Minimum age is 18");
        }
        System.out.println("Registered");
    }
    public static void main(String[] args) {
        try {
            register(15);
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
        register(20);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/AgeValidation.java
java -cp out AgeValidation
```

**Output:**

```text
Minimum age is 18
Registered
```

register rejects invalid age by throwing an exception. The caller decides how to handle that specific error. The valid call proceeds normally.

## A common mistake

Do not place catch (Exception e) before a catch for one of its subclasses: the latter becomes unreachable. finally is not an unconditional guarantee in unusual situations such as a JVM terminating abruptly.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>Which keyword raises an exception?</summary>

throw.

</details>

<details>
<summary>Do unchecked exceptions have to be declared or caught by the compiler?</summary>

No.

</details>

---

[← Packages, imports and access modifiers](../14-packages-access/README.md) · [Course index](../../README.md) · [Reading and writing text files →](../16-file-handling/README.md)
