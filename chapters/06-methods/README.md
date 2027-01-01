# 06. Methods: break a problem into smaller tasks

[← Previous](../05-loops/README.md) · [All chapters](../../README.md) · [Next →](../07-arrays/README.md)

**Your goal** — Follow a call into a method and bring its result back to the caller.

## The problem

A cafe cashier can calculate a bill, apply a discount and print a receipt. These are three different jobs. Instead of putting all instructions in one long main method, we can give each job its own name.

### A method performs a named task

A method can receive inputs called parameters and send an answer back with return. When you call it, the values you pass are arguments. A method declared void returns no value.

A local variable belongs to the block where it is declared. It cannot be accessed everywhere in a program.

For these examples we use static methods so they can be called directly from static main. Object methods will come later.

Java passes all arguments by value. For a primitive, the value itself is copied. For a reference, the reference value is copied; the object is not cloned.

### Method overloading

Two methods may share a name when their parameter lists differ by number, type or order of types. A return type alone does not create a distinct overload.

---

## Where does a returned value go?

At `calculateTotal(25, 4)`, Java copies 25 into the parameter price and 4 into quantity. Those names belong to the call. The caller pauses while the method calculates 100. The return statement ends the call and supplies 100 to the assignment in main. A second call gets its own parameters.

Java passes arguments by value. For a primitive, the copy contains the number itself. For an object, the copy contains a reference. Two references can reach the same object, a distinction you will test in Chapter 09.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/06-methods`, use the shorter commands under **Run it**.

### Example 1: CafeBill

[CafeBill.java](examples/CafeBill.java)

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

<!-- course-visual:start -->
**Predict before watching.** Where does the returned total go?

[**Play CafeBill.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#CafeBill)

<details>
<summary>Watch the repeating diagram</summary>

![calculateTotal receives 25 and 4, returns 100, and printBill prints the total.](../../assets/diagrams/06-methods.svg)

calculateTotal receives 25 and 4, returns 100, and printBill prints the total.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. main calls calculateTotal; a separate method frame appears.
2. Pass argument 25 by value into parameter price.
3. Pass argument 4 by value into parameter quantity.
4. Multiply the two parameter values to produce 100.
5. Return 100 and assign it to amount in main.
6. calculateTotal returns. printBill gets a copy of amount in parameter total.
7. printBill receives the value and displays the result.

</details>
<!-- course-visual:end -->

**Run it**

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

[AreaCalculator.java](examples/AreaCalculator.java)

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

<!-- course-visual-example-2:start -->
**Predict before watching.** Which arguments select the second overload?

[**Play AreaCalculator.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#AreaCalculator)

<details>
<summary>Watch the repeating diagram</summary>

![area(5) calls the one-parameter overload; area(5, 3) calls the two-parameter overload.](../../assets/diagrams/06-methods-example-2.svg)

area(5) calls the one-parameter overload; area(5, 3) calls the two-parameter overload.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. One int argument matches area(int side).
2. Calculate 5 × 5 and return 25.
3. The first println prints the returned area.
4. Two int arguments match the second overload.
5. Calculate 5 × 3 and return 15.
6. The second println writes 15.

</details>
<!-- course-visual-example-2:end -->

**Run it**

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

## Debug it

Why can you print the result of area(5) but fail to assign the result of printBill(100)?

<details>
<summary>Check your reasoning</summary>

The first method returns an int. The second declares void and only produces output. Keep the numeric value in a variable before printing.

</details>

### A common mistake

If a method promises to return an int, every reachable completion path must return a value. Do not assume that printing an answer is the same as returning it.

## Try it and check

Trace `calculateTotal(25, 4)` in three columns on paper. In the caller, note the two arguments. In the method, note the matching parameter values. Back in the caller, write the integer the method returned into `amount`. Repeat with a quantity of zero to see how the same method produces a total of zero.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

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

[← Previous](../05-loops/README.md) · [All chapters](../../README.md) · [Next →](../07-arrays/README.md)
