# 09. Classes, objects and constructors

[← Previous](../08-strings/README.md) · [All chapters](../../README.md) · [Next →](../10-static-encapsulation/README.md)

**Your goal** — Distinguish creating an object from copying a reference.

## The problem

Think about the student admission form used in a college. The form has a common design: name, roll number and course. Every student has different values. A class describes the design; each student admitted is a separate object.

### From class to object

A class defines fields (state) and methods (behavior). An object is an instance of a class created with new. A reference variable lets you access that object.

A constructor initialises a new object. It has the same name as the class and no return type, not even void. If a class declares no constructors, the compiler supplies a no-argument default constructor. Once you declare a constructor, that automatic one is not supplied.

The this keyword refers to the current object. It helps distinguish a field from a method or constructor parameter with the same name.

Two references can point to the same object. Changing that object's field through one reference can be observed through the other. When an object is no longer reachable, it can become eligible for garbage collection; Java does not promise exactly when it will be collected.

---

## How many accounts exist?

Each execution of `new Account(100)` creates a separate account. The constructor receives 100 and sets the field on that account. In `this.balance = balance`, the left side names the field and the right side names the parameter.

Now draw two labels a and b pointing at one account. The assignment `b = a` copies the reference. A deposit through b updates the same balance visible through a. Reassigning b to a fresh account moves only that label. This is also why a method can change the fields of an object passed to it.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/09-classes-objects`, use the shorter commands under **Run it**.

### Example 1: StudentDemo

[StudentDemo.java](examples/StudentDemo.java)

```java
class Student {
    String name;
    int rollNo;

    Student(String name, int rollNo) {
        this.name = name;
        this.rollNo = rollNo;
    }

    void introduce() {
        System.out.println(rollNo + ": " + name);
    }
}

public class StudentDemo {
    public static void main(String[] args) {
        Student s1 = new Student("Anu", 101);
        Student s2 = new Student("Ravi", 102);
        s1.introduce();
        s2.introduce();
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** Which fields belong to the second student?

[**Play StudentDemo.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#StudentDemo)

<details>
<summary>Watch the repeating diagram</summary>

![new Student creates two distinct objects. Each introduce call reads the fields of its receiver.](../../assets/diagrams/09-classes-objects.svg)

new Student creates two distinct objects. Each introduce call reads the fields of its receiver.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Allocate the first Student; s1 will refer to this object.
2. The constructor stores Anu in the first object's own name field.
3. Store 101 in the first object's rollNo.
4. Construction completes. Assign the new object's reference to s1.
5. Allocate a separate Student. s2 refers to object #2.
6. The second constructor stores Ravi in its own name field.
7. Store 102 without modifying the first student.
8. Construction completes. Assign the new object's reference to s2.
9. The receiver is object #1; introduce reads Anu and 101.
10. The receiver is object #2; its fields produce the second line.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/StudentDemo.java
java -cp out StudentDemo
```

**Output:**

```text
101: Anu
102: Ravi
```

new creates two different Student objects. Each constructor gives that object's fields their initial values. introduce uses the fields of the object on which it is called.

### Example 2: BankAccountReference

[BankAccountReference.java](examples/BankAccountReference.java)

```java
class Account {
    int balance;

    Account(int balance) {
        this.balance = balance;
    }

    void deposit(int amount) {
        balance += amount;
    }
}

public class BankAccountReference {
    public static void main(String[] args) {
        Account a = new Account(100);
        Account b = a;
        b.deposit(50);
        System.out.println(a.balance);
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** Which balance will the first reference see?

[**Play BankAccountReference.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#BankAccountReference)

<details>
<summary>Watch the repeating diagram</summary>

![b = a does not create another object; depositing through b changes the balance observed through a.](../../assets/diagrams/09-classes-objects-example-2.svg)

b = a does not create another object; depositing through b changes the balance observed through a.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Create a single Account object and store its reference in a.
2. The constructor stores 100 in that object's balance.
3. Copy the reference from a into b. No second Account is created.
4. Call deposit through b, which points to the same Account.
5. Add 50 to the existing 100. The single balance becomes 150.
6. Reading through a sees the updated balance of 150.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/BankAccountReference.java
java -cp out BankAccountReference
```

**Output:**

```text
150
```

b = a copies the reference, not the Account object. Both variables refer to the same Account. Depositing through b changes the object that a can also see.

## Debug it

Replace Account b = a with Account b = new Account(100). What will a.balance show after b deposits 50?

<details>
<summary>Check your reasoning</summary>

It stays at 100 because the deposit changed a separate account.

</details>

### A common mistake

A constructor is not a normal method and does not return anything. Do not add void before its name. Setting two references equal does not create a second object.

## Try it and check

Draw two diagrams. In the first, two variables point to two separately created objects. In the second, the variables are aliases for one object. Change a field through the first variable in both diagrams and predict what reading through the second will show. Use a different label for each object and each reference.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>What is a class?</summary>

A definition of a type with its state and behavior.

</details>

<details>
<summary>Does b = a create a new object?</summary>

No. It copies a reference value.

</details>

---

[← Previous](../08-strings/README.md) · [All chapters](../../README.md) · [Next →](../10-static-encapsulation/README.md)
