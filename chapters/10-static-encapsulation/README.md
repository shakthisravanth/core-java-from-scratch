# 10. Static members and encapsulation

[← Classes, objects and constructors](../09-classes-objects/README.md) · [Course index](../../README.md) · [Inheritance and super →](../11-inheritance/README.md)

## Let's understand it first

Every student has an individual admission number, but the college may want one shared count of total admissions. Similarly, a wallet has a balance, but allowing anyone to change it to -500 is a bad design. These two situations introduce static and encapsulation.

<!-- course-visual:start -->
**Predict before watching.** How many counters do the two admissions share?

<details>
<summary>Watch AdmissionCounter.java step by step</summary>

![Both constructor calls increment the same static count. The names remain separate.](../../assets/diagrams/10-static-encapsulation.svg)

Both constructor calls increment the same static count. The names remain separate.

</details>

[Open the offline player file](../../docs/index.html#AdmissionCounter) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Instance vs static

An instance field belongs to an individual object. A static field belongs to the loaded class and is shared by instances of that class. Call static members through the class name. An instance method can work with the current object's fields; a static method has no current object (this).

### Encapsulation is more than getters and setters

Keep a class's internal state private and expose meaningful operations. Instead of public balance, provide deposit and withdraw methods that maintain the object's rules. Give a getter when someone needs to read the value, not a setter merely because a field exists.

### Access modifiers at a glance

private members are accessible within the declaring class (and its nest). public gives general access, subject to the class being accessible. We will distinguish protected and package-private access in the packages chapter.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: AdmissionCounter

**Source:** [AdmissionCounter.java](examples/AdmissionCounter.java)

#### AdmissionCounter.java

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

**Run from this chapter's folder:**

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

**Source:** [WalletDemo.java](examples/WalletDemo.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** Does a rejected withdrawal change the balance?

<details>
<summary>Watch WalletDemo.java step by step</summary>

![deposit(50) raises the balance to 150. withdraw(200) is rejected; withdraw(30) succeeds, leaving 120.](../../assets/diagrams/10-static-encapsulation-example-2.svg)

deposit(50) raises the balance to 150. withdraw(200) is rejected; withdraw(30) succeeds, leaving 120.

</details>

[Open the offline player file](../../docs/index.html#WalletDemo) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### WalletDemo.java

```java
class Wallet {
    private int balance = 100;

    public void deposit(int amount) {
        if (amount > 0) balance += amount;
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

**Run from this chapter's folder:**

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

## A common mistake

Do not make every field static just to access it from main. Make a member static only if it belongs to the class rather than an individual object. A public setter for balance would bypass the wallet's validation.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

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

[← Classes, objects and constructors](../09-classes-objects/README.md) · [Course index](../../README.md) · [Inheritance and super →](../11-inheritance/README.md)
