# 18. Wrapper classes and generics

[← Multithreading fundamentals](../17-threads/README.md) · [Course index](../../README.md) · [Collections framework and Lists →](../19-collections-lists/README.md)

## Let's understand it first

A library wants a box that stores books, and a classroom wants a box that stores notebooks. Rather than writing a new storage class for every kind of object, we can describe the type of contents when we use it. This is what generics allow.

<!-- course-visual:start -->
**Predict before watching.** When does an Integer become an int?

<details>
<summary>Watch WrapperDemo.java step by step</summary>

![85 is boxed and unboxed; Integer.parseInt converts "42" to 42; the addition gives 127.](../../assets/diagrams/18-wrappers-generics.svg)

85 is boxed and unboxed; Integer.parseInt converts "42" to 42; the addition gives 127.

</details>

[Open the offline player file](../../docs/index.html#WrapperDemo) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Primitive and wrapper types

Java provides classes for primitive values: Integer for int, Double for double, Boolean for boolean, Character for char and similar wrappers for the other primitives.

Autoboxing lets Java convert a primitive value to its wrapper as needed. Unboxing converts a wrapper back to a primitive. Wrappers are objects and can be null; unboxing null throws a NullPointerException. Use equals for comparing wrapper contents instead of relying on == between wrapper objects.

### Generics provide type safety

A generic class or method accepts a type parameter. Box<String> can store a String, Box<Integer> can store an Integer. The compiler helps catch incorrect types before the program runs.

Generic type arguments are reference types, not primitive types. Write Box<Integer>, not Box<int>. Avoid raw types like Box without a type argument; they lose useful compile-time checks.

A generic method declares its own type parameter before its return type. This helps reuse a method with several types while preserving their type information at compile time.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: WrapperDemo

**Source:** [WrapperDemo.java](examples/WrapperDemo.java)

#### WrapperDemo.java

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

**Run from this chapter's folder:**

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

**Source:** [StorageBox.java](examples/StorageBox.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** What type does the second get return?

<details>
<summary>Watch StorageBox.java step by step</summary>

![Put Anu into a Box<String> and 90 into a Box<Integer>; get returns their corresponding types.](../../assets/diagrams/18-wrappers-generics-example-2.svg)

Put Anu into a Box<String> and 90 into a Box<Integer>; get returns their corresponding types.

</details>

[Open the offline player file](../../docs/index.html#StorageBox) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### StorageBox.java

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

**Run from this chapter's folder:**

```bash
javac -d out examples/StorageBox.java
java -cp out StorageBox
```

**Output:**

```text
Anu
90
```

T is a type parameter. For Box<String>, put accepts String and get returns String. For Box<Integer>, Java uses Integer instead. This is preparation for List<String> and Map<Integer, String>.

## A common mistake

Integer a = null; int b = a; compiles but fails at runtime because null cannot be unboxed. A generic container cannot use int as its type parameter. Prefer typed containers over raw types.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>Can List<int> be used?</summary>

No. Use List<Integer>.

</details>

<details>
<summary>What does generics help catch?</summary>

Incorrect element types at compile time.

</details>

---

[← Multithreading fundamentals](../17-threads/README.md) · [Course index](../../README.md) · [Collections framework and Lists →](../19-collections-lists/README.md)
