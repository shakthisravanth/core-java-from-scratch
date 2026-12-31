# 08. Strings and StringBuilder

[← Arrays: storing several values under one name](../07-arrays/README.md) · [Course index](../../README.md) · [Classes, objects and constructors →](../09-classes-objects/README.md)

## Let's understand it first

A student types a name with extra spaces, and the application must clean it before showing a valid ID. A message may need to be built from several pieces. Text processing is a daily part of software.

<!-- course-visual:start -->
**Predict before watching.** Which character is at index zero?

<details>
<summary>Watch StudentId.java step by step</summary>

![trim returns a String value without changing name; length, substring, equals and charAt read cleaned.](../../assets/diagrams/08-strings.svg)

trim returns a String value without changing name; length, substring, equals and charAt read cleaned.

</details>

[Open the offline player file](../../docs/index.html#StudentId) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### A String represents text

String objects are immutable: their contents cannot change after construction. Operations such as trim, toUpperCase and replace return a String; use the returned value.

Useful methods:

| Method | Purpose |
| --- | --- |
| length() | Number of UTF-16 code units; for ordinary English text, character count |
| charAt(i) | Code unit at position i |
| substring(start, end) | Part of a string; end is excluded |
| equals(other) | Content equality |
| equalsIgnoreCase(other) | Case-insensitive comparison |
| trim() | Remove leading/trailing basic whitespace |
| contains(text) | Check for part of the string |
| split(regex) | Split using a regular expression |

Use equals, not ==, for content comparison. == compares references for objects.

### StringBuilder

If you need to repeatedly build text, use a StringBuilder. Its append method changes that builder; toString converts it to a String. It is mutable.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: StudentId

**Source:** [StudentId.java](examples/StudentId.java)

#### StudentId.java

```java
public class StudentId {
    public static void main(String[] args) {
        String name = "  Anu  ";
        String cleaned = name.trim();
        System.out.println(cleaned);
        System.out.println(cleaned.length());
        System.out.println(cleaned.substring(0, 2));
        System.out.println(cleaned.equals("Anu"));
        System.out.println(cleaned.charAt(0));
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/StudentId.java
java -cp out StudentId
```

**Output:**

```text
Anu
3
An
true
A
```

trim returns a cleaned String. The original name variable still refers to the original text. substring(0, 2) includes positions 0 and 1.

### Example 2: AttendanceMessage

**Source:** [AttendanceMessage.java](examples/AttendanceMessage.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** What changes each time append runs?

<details>
<summary>Watch AttendanceMessage.java step by step</summary>

![The same StringBuilder receives Anu, Ravi and Meera in order; toString produces the final String.](../../assets/diagrams/08-strings-example-2.svg)

The same StringBuilder receives Anu, Ravi and Meera in order; toString produces the final String.

</details>

[Open the offline player file](../../docs/index.html#AttendanceMessage) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### AttendanceMessage.java

```java
public class AttendanceMessage {
    public static void main(String[] args) {
        String[] names = {"Anu", "Ravi", "Meera"};
        StringBuilder message = new StringBuilder("Present: ");
        for (int i = 0; i < names.length; i++) {
            if (i > 0) message.append(", ");
            message.append(names[i]);
        }
        System.out.println(message.toString());
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/AttendanceMessage.java
java -cp out AttendanceMessage
```

**Output:**

```text
Present: Anu, Ravi, Meera
```

Build the message one name at a time. The separator goes before every name except the first, so there is no trailing comma.

## A common mistake

String indexes start at 0, just like array indexes, but length() is a method. Use equals for content. Calling name.trim() without storing its result does not change name.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>Does trim modify a String object?</summary>

No. It returns a String result.

</details>

<details>
<summary>What compares String contents?</summary>

equals (or equalsIgnoreCase if that is intended).

</details>

---

[← Arrays: storing several values under one name](../07-arrays/README.md) · [Course index](../../README.md) · [Classes, objects and constructors →](../09-classes-objects/README.md)
