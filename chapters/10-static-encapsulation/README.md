# 10. Static members and encapsulation

[← Previous](../09-classes-objects/README.md) · [All chapters](../../README.md) · [Next →](../11-inheritance/README.md)

**Your goal** — Separate shared class state from rules enforced by each object.

## The problem

Every student has an individual admission number, but the college may want one shared count of total admissions. Similarly, a wallet has a balance, but allowing anyone to change it to -500 is a bad design. These two situations introduce static and encapsulation.

### Instance vs static

An instance field belongs to an individual object. A static field belongs to the loaded class and is shared by instances of that class. Call static members through the class name. An instance method can work with the current object's fields; a static method has no current object (this).

### Encapsulation is more than getters and setters

Keep a class's internal state private and expose meaningful operations. Instead of public balance, provide deposit and withdraw methods that maintain the object's rules. Give a getter when someone needs to read the value, not a setter merely because a field exists.

### Access modifiers at a glance

private members are accessible within the declaring class (and its nest). public gives general access, subject to the class being accessible. We will distinguish protected and package-private access in the packages chapter.

---

## Who should control a balance?

A wallet should decide whether a withdrawal is valid. Making the balance private forces callers to use the methods you expose. Start with 100, deposit 50, then request 200. A failed request must leave 150 available for the next valid withdrawal. Test both the return value and the remaining balance.

An admission counter has a different owner. All admissions contribute to one total, so the counter belongs to the class. The student name belongs to each admission. Ask whether changing a value should affect every instance before choosing static.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/10-static-encapsulation`, use the shorter commands under **Run it**.

### Example 1: AdmissionCounter

[AdmissionCounter.java](examples/AdmissionCounter.java)

```java
class Admission {
    static int count = 0;
    String studentName;

    Admission(String studentName) {
        this.studentName = studentName;
        count++;
    }
}

public class AdmissionCounter {
    public static void main(String[] args) {
        Admission a = new Admission("Anu");
        Admission b = new Admission("Ravi");
        System.out.println(a.studentName);
        System.out.println(b.studentName);
        System.out.println("Admissions: " + Admission.count);
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** How many counters do the two admissions share?

[**Play AdmissionCounter.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#AdmissionCounter)

<details>
<summary>Watch the repeating diagram</summary>

![Both constructor calls increment the same static count. The names remain separate.](../../assets/diagrams/10-static-encapsulation.svg)

Both constructor calls increment the same static count. The names remain separate.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. The class-level counter begins at zero.
2. Create the first admission object.
3. Store Anu in object #1.
4. Increment the shared counter from 0 to 1.
5. Create a separate object for Ravi.
6. Store Ravi in object #2; Anu stays unchanged.
7. The second constructor increments the same class variable to 2.
8. Read the name belonging to a.
9. Read the name belonging to b.
10. Both admissions share one count: 2.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/AdmissionCounter.java
java -cp out AdmissionCounter
```

**Output:**

```text
Anu
Ravi
Admissions: 2
```

Names belong to individual objects. count is shared and increases whenever this constructor runs.

### Example 2: WalletDemo

[WalletDemo.java](examples/WalletDemo.java)

```java
class Wallet {
    private int balance = 100;

    public boolean deposit(int amount) {
        if (amount <= 0 || amount > Integer.MAX_VALUE - balance) return false;
        balance += amount;
        return true;
    }

    public boolean withdraw(int amount) {
        if (amount <= 0 || amount > balance) return false;
        balance -= amount;
        return true;
    }

    public int getBalance() {
        return balance;
    }
}

public class WalletDemo {
    public static void main(String[] args) {
        Wallet wallet = new Wallet();
        wallet.deposit(50);
        System.out.println(wallet.withdraw(200));
        System.out.println(wallet.withdraw(30));
        System.out.println(wallet.getBalance());
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** Does a rejected withdrawal change the balance?

[**Play WalletDemo.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#WalletDemo)

<details>
<summary>Watch the repeating diagram</summary>

![deposit(50) raises the balance to 150. withdraw(200) is rejected; withdraw(30) succeeds, leaving 120.](../../assets/diagrams/10-static-encapsulation-example-2.svg)

deposit(50) raises the balance to 150. withdraw(200) is rejected; withdraw(30) succeeds, leaving 120.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Create a Wallet whose balance starts at 100.
2. Pass the amount through the public deposit method.
3. 50 passes both checks. The balance is still 100 before the deposit.
4. 50 is positive and fits. Update the private balance to 150.
5. The deposit returns true. The caller ignores this result, so nothing prints.
6. Request a withdrawal of 200 through the public method.
7. 200 exceeds 150. Return false without changing balance.
8. A new withdrawal request of 30 is valid.
9. Subtract 30 from 150, leaving 120.
10. Return true to the caller and print it.
11. getBalance reads the private field and returns 120.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/WalletDemo.java
java -cp out WalletDemo
```

**Output:**

```text
false
true
120
```

The first withdrawal is rejected because 200 exceeds the balance. The second is accepted. No outside code can directly assign a negative value to balance.

## Debug it

Why does a static wallet balance make a second customer see the first customer’s deposits?

<details>
<summary>Check your reasoning</summary>

All instances access the same field. Keep each balance on its own instance and reserve static for intentionally shared state.

</details>

### A common mistake

Do not make every field static just to access it from main. Make a member static only if it belongs to the class rather than an individual object. A public setter for balance would bypass the wallet's validation.

## Try it and check

Trace the shared `Admission.count` separately from `a.studentName` and `b.studentName`. In the wallet, try adding 0, adding a negative amount, or depositing `Integer.MAX_VALUE` into the initial balance of 100. All three return `false` and leave the balance at 100. Withdrawing exactly 100 returns `true` and leaves 0. A further withdrawal of 1 returns `false` and leaves 0.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>Where does an instance field belong?</summary>

To a particular object.

</details>

<details>
<summary>Why keep balance private?</summary>

So the class controls how balance is changed and protects its rules.

</details>

---

[← Previous](../09-classes-objects/README.md) · [All chapters](../../README.md) · [Next →](../11-inheritance/README.md)
