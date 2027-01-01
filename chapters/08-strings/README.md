# 08. Strings and StringBuilder

[← Previous](../07-arrays/README.md) · [All chapters](../../README.md) · [Next →](../09-classes-objects/README.md)

**Your goal** — Explain how text operations affect the original string.

## The problem

A student types a name with extra spaces, and the application must clean it before showing a valid ID. A message may need to be built from several pieces. Text processing is a daily part of software.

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

## Which characters does a slice include?

For `"Anu"`, the positions are A at 0, n at 1 and u at 2. The call `substring(0, 2)` starts at 0 and stops before 2. The difference between the endpoints gives the length. The original text still has three characters.

Java can share string literals through a pool. Two references can therefore compare equal with `==` in one example and differ when one string comes from input. Use `equals` to compare text. Use a StringBuilder for repeated edits, then call `toString()` when you need a String.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/08-strings`, use the shorter commands under **Run it**.

### Example 1: StudentId

[StudentId.java](examples/StudentId.java)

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

<!-- course-visual:start -->
**Predict before watching.** Which character is at index zero?

[**Play StudentId.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#StudentId)

<details>
<summary>Watch the repeating diagram</summary>

![trim returns a String value without changing name; length, substring, equals and charAt read cleaned.](../../assets/diagrams/08-strings.svg)

trim returns a String value without changing name; length, substring, equals and charAt read cleaned.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. name refers to text with leading and trailing spaces.
2. trim removes the surrounding spaces from the returned value; name remains unchanged.
3. Print the cleaned text, Anu.
4. There are three characters in cleaned.
5. Take index 0 up to, but not including, index 2: An.
6. equals compares the text content, so this is true.
7. Index 0 contains A. Read the character, not the whole String.

</details>
<!-- course-visual:end -->

**Run it**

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

[AttendanceMessage.java](examples/AttendanceMessage.java)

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

<!-- course-visual-example-2:start -->
**Predict before watching.** What changes each time append runs?

[**Play AttendanceMessage.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#AttendanceMessage)

<details>
<summary>Watch the repeating diagram</summary>

![The same StringBuilder receives Anu, Ravi and Meera in order; toString produces the final String.](../../assets/diagrams/08-strings-example-2.svg)

The same StringBuilder receives Anu, Ravi and Meera in order; toString produces the final String.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Create one builder containing the prefix Present:.
2. Append Anu to the same builder. The prefix stays in place.
3. Next iteration: append a separator before the next name.
4. Append Ravi after the separator.
5. Append another separator.
6. Append Meera; the existing text stays unchanged.
7. toString returns the completed String, then println prints it.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/AttendanceMessage.java
java -cp out AttendanceMessage
```

**Output:**

```text
Present: Anu, Ravi, Meera
```

Build the message one name at a time. The separator goes before every name except the first, so there is no trailing comma.

## Debug it

Why does calling name.trim() alone leave spaces in the next printout?

<details>
<summary>Check your reasoning</summary>

String methods return a result. Store it in a variable and print that variable.

</details>

### A common mistake

String indexes start at 0, just like array indexes, but length() is a method. Use equals for content. Calling name.trim() without storing its result does not change name.

## Try it and check

Print `name` between square brackets before and after `name.trim()`, then print `cleaned`. Only the string stored in `cleaned` has no outside spaces. Try `cleaned.equals(new String("Anu"))` and compare it with `cleaned == new String("Anu")`. The text compares equal, while the references point to distinct objects.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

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

[← Previous](../07-arrays/README.md) · [All chapters](../../README.md) · [Next →](../09-classes-objects/README.md)
