# 06. Methods: break a problem into smaller tasks

[← Loops: repeating work without repeating code](../05-loops/README.md) · [Course index](../../README.md) · [Arrays: storing several values under one name →](../07-arrays/README.md)

## Let's understand it first

A cafe cashier can calculate a bill, apply a discount and print a receipt. These are three different jobs. Instead of putting all instructions in one long main method, we can give each job its own name.

<!-- course-visual:start -->
**Predict before watching.** Where does the returned total go?

<details>
<summary>Watch CafeBill.java step by step</summary>

![calculateTotal receives 25 and 4, returns 100, and printBill prints the total.](../../assets/diagrams/06-methods.svg)

calculateTotal receives 25 and 4, returns 100, and printBill prints the total.

</details>

[Open the offline player file](../../docs/index.html#CafeBill) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### A method performs a named task

A method can receive inputs called parameters and send an answer back with return. When you call it, the values you pass are arguments. A method declared void returns no value.

A local variable belongs to the block where it is declared. It cannot be accessed everywhere in a program.

For these examples we use static methods so they can be called directly from static main. Object methods will come later.

Java passes all arguments by value. For a primitive, the value itself is copied. For a reference, the reference value is copied; the object is not cloned.

### Method overloading

Two methods may share a name when their parameter lists differ by number, type or order of types. A return type alone does not create a distinct overload.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: CafeBill

**Source:** [CafeBill.java](examples/CafeBill.java)

#### CafeBill.java

```java
public class CafeBill {
    static int calculateTotal(int price, int quantity) {
        return price * quantity;
    }

    static void printBill(int total) {
        System.out.println("Total: " + total);
    }

    public static void main(String[] args) {
        int amount = calculateTotal(25, 4);
        printBill(amount);
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/CafeBill.java
java -cp out CafeBill
```

**Output:**

```text
Total: 100
```

main sends 25 and 4 to calculateTotal. The method returns 100. main stores that answer and passes it to printBill.

### Example 2: AreaCalculator

**Source:** [AreaCalculator.java](examples/AreaCalculator.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Which arguments select the second overload?

<details>
<summary>Watch AreaCalculator.java step by step</summary>

![area(5) calls the one-parameter overload; area(5, 3) calls the two-parameter overload.](../../assets/diagrams/06-methods-example-2.svg)

area(5) calls the one-parameter overload; area(5, 3) calls the two-parameter overload.

</details>

[Open the offline player file](../../docs/index.html#AreaCalculator) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### AreaCalculator.java

```java
public class AreaCalculator {
    static int area(int side) {
        return side * side;
    }

    static int area(int length, int width) {
        return length * width;
    }

    public static void main(String[] args) {
        System.out.println(area(5));
        System.out.println(area(5, 3));
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out examples/AreaCalculator.java
java -cp out AreaCalculator
```

**Output:**

```text
25
15
```

area(5) matches the one-parameter method, while area(5, 3) matches the two-parameter method.

## A common mistake

If a method promises to return an int, every reachable completion path must return a value. Do not assume that printing an answer is the same as returning it.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

## Check your understanding

<details>
<summary>What is the difference between return and println?</summary>

return sends a value to the caller; println displays a value.

</details>

<details>
<summary>Can return type alone overload a method?</summary>

No. The parameter list must differ.

</details>

---

[← Loops: repeating work without repeating code](../05-loops/README.md) · [Course index](../../README.md) · [Arrays: storing several values under one name →](../07-arrays/README.md)
