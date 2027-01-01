# 18. Wrapper classes and generics

[← Previous](../17-threads/README.md) · [All chapters](../../README.md) · [Next →](../19-collections-lists/README.md)

**Your goal** — Keep a container type-safe and identify automatic conversions.

## The problem

A library wants a box that stores books, and a classroom wants a box that stores notebooks. Rather than writing a new storage class for every kind of object, we can describe the type of contents when we use it. This is what generics allow.

### Primitive and wrapper types

Java provides classes for primitive values: Integer for int, Double for double, Boolean for boolean, Character for char and similar wrappers for the other primitives.

Autoboxing lets Java convert a primitive value to its wrapper as needed. Unboxing converts a wrapper back to a primitive. Wrappers are objects and can be null; unboxing null throws a NullPointerException. Use equals for comparing wrapper contents instead of relying on == between wrapper objects.

### Generics provide type safety

A generic class or method accepts a type parameter. `Box<String>` can store a String, `Box<Integer>` can store an Integer. The compiler helps catch incorrect types before the program runs.

Generic type arguments are reference types, not primitive types. Write `Box<Integer>`, not `Box<int>`. Avoid raw types like Box without a type argument; they lose useful compile-time checks.

A generic method declares its own type parameter before its return type. This helps reuse a method with several types while preserving their type information at compile time.

---

## What does the type parameter promise?

A `Box<String>` accepts a String and returns a String. A `Box<Integer>` uses the same implementation but enforces a different element type. Java can wrap a primitive int into Integer on assignment and unpack it when arithmetic needs a primitive. A null Integer cannot be unpacked into a number.

A bound such as `T extends Number` lets the implementation call Number methods. A parameter of type `List<? extends Number>` can read numbers from different numeric lists. Adding an arbitrary number is unsafe because the concrete list might accept only integers.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/18-wrappers-generics`, use the shorter commands under **Run it**.

### Example 1: WrapperDemo

[WrapperDemo.java](examples/WrapperDemo.java)

```java
public class WrapperDemo {
    public static void main(String[] args) {
        int marks = 85;
        Integer boxed = marks;
        int again = boxed;
        int parsed = Integer.parseInt("42");
        System.out.println(boxed);
        System.out.println(again + parsed);
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** When does an Integer become an int?

[**Play WrapperDemo.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#WrapperDemo)

<details>
<summary>Watch the repeating diagram</summary>

![85 is boxed and unboxed; Integer.parseInt converts "42" to 42; the addition gives 127.](../../assets/diagrams/18-wrappers-generics.svg)

85 is boxed and unboxed; Integer.parseInt converts "42" to 42; the addition gives 127.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Autoboxing converts the primitive value 85 to an Integer reference.
2. Unboxing obtains the primitive int value 85.
3. Parse numeric text to produce the primitive int 42.
4. Printing the wrapper displays 85.
5. Add the two primitive values: 85 + 42 = 127.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/WrapperDemo.java
java -cp out WrapperDemo
```

**Output:**

```text
85
127
```

Java boxes marks into an Integer object, unboxes it to an int, and parses the number in a String.

### Example 2: StorageBox

[StorageBox.java](examples/StorageBox.java)

```java
class Box<T> {
    private T value;
    void put(T value) { this.value = value; }
    T get() { return value; }
}

public class StorageBox {
    public static void main(String[] args) {
        Box<String> name = new Box<>();
        name.put("Anu");
        Box<Integer> marks = new Box<>();
        marks.put(90);
        System.out.println(name.get());
        System.out.println(marks.get());
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** What type does the second get return?

[**Play StorageBox.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#StorageBox)

<details>
<summary>Watch the repeating diagram</summary>

![Put Anu into a Box<String> and 90 into a Box<Integer>; get returns their corresponding types.](../../assets/diagrams/18-wrappers-generics-example-2.svg)

Put Anu into a `Box<String>` and 90 into a `Box<Integer>`; get returns their corresponding types.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. The compiler checks that the first box is used with String values.
2. Anu matches String; put stores it inside the name box.
3. Create an independent Integer box.
4. 90 is autoboxed and passed to put for the Integer box.
5. get on `Box<String>` returns the name String.
6. get on `Box<Integer>` returns its Integer value.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/StorageBox.java
java -cp out StorageBox
```

**Output:**

```text
Anu
90
```

T is a type parameter. For `Box<String>`, put accepts String and get returns String. For `Box<Integer>`, Java uses Integer instead. This is preparation for `List<String>` and `Map<Integer, String>`.

## Debug it

Why does `Box<int>` fail to compile?

<details>
<summary>Check your reasoning</summary>

Type arguments must be reference types. Use Integer and let boxing handle primitive values.

</details>

### A common mistake

Integer a = null; int b = a; compiles but fails at runtime because null cannot be unboxed. A generic container cannot use int as its type parameter. Prefer typed containers over raw types.

## Try it and check

After running the typed holder, try storing a `Double` in a holder declared with `String`. Predict a compile error. Then remove the invalid statement and use `Integer` to hold the value `42`. Explain which part comes from autoboxing and which part comes from the declared type parameter.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>Can `List<int>` be used?</summary>

No. Use `List<Integer>`.

</details>

<details>
<summary>What does generics help catch?</summary>

Incorrect element types at compile time.

</details>

---

[← Previous](../17-threads/README.md) · [All chapters](../../README.md) · [Next →](../19-collections-lists/README.md)
