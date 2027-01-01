# 12. Polymorphism, override, Object and final

[← Previous](../11-inheritance/README.md) · [All chapters](../../README.md) · [Next →](../13-abstraction-interfaces/README.md)

**Your goal** — Predict the implementation selected for an overridden method.

## The problem

Different notification types send messages in different ways. An email notification and an SMS notification both send, but the actual work is different. One common reference type can represent either kind of notification.

### Same operation, different implementation

**Method overloading:** same method name, different parameter lists; the compiler resolves a matching overload.

**Method overriding:** a subclass supplies an implementation of an inherited instance method with a compatible signature. Java selects the appropriate overridden instance method at runtime based on the actual object. Use @Override so the compiler checks your intention.

A parent-type reference can point to a child object. It can invoke operations visible through the declared type, while overridden behavior is chosen from the actual object.

### Object and final

Every ordinary class ultimately inherits from Object. toString returns a textual representation. When printing an object through println, Java normally uses its string representation.

final on a variable/reference prevents reassignment after initialisation (it does not necessarily make the referenced object's contents immutable). A final method cannot be overridden. A final class cannot be subclassed.

---

## What does Java know at each stage?

At compile time Java checks whether Notification declares a compatible send method. At runtime it follows the reference to the receiving object. An EmailNotification supplies one implementation. Reassigning the same variable to an SmsNotification changes the receiver of the next call.

Overloading works differently. The compiler selects a signature from the declared argument types. Overriding keeps the signature and supplies a new implementation. The annotation `@Override` asks the compiler to verify that relationship.

## Worked examples

Start at the repository root if you copy **Run Locally** from the lab. If your terminal is already in `chapters/12-polymorphism`, use the shorter commands under **Run it**.

### Example 1: NotificationDemo

[NotificationDemo.java](examples/NotificationDemo.java)

```java
class Notification {
    void send() {
        System.out.println("Sending notification");
    }
}

class EmailNotification extends Notification {
    @Override
    void send() {
        System.out.println("Sending email");
    }
}

class SmsNotification extends Notification {
    @Override
    void send() {
        System.out.println("Sending SMS");
    }
}

public class NotificationDemo {
    public static void main(String[] args) {
        Notification n = new EmailNotification();
        n.send();
        n = new SmsNotification();
        n.send();
    }
}
```

<!-- course-visual:start -->
**Predict before watching.** Which implementation handles each notification?

[**Play NotificationDemo.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#NotificationDemo)

<details>
<summary>Watch the repeating diagram</summary>

![n first refers to EmailNotification, then SmsNotification. The same send() call executes different methods.](../../assets/diagrams/12-polymorphism.svg)

n first refers to EmailNotification, then SmsNotification. The same send() call executes different methods.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. The reference type is Notification, but the object is EmailNotification.
2. The runtime receiver selects EmailNotification.send().
3. The overridden email implementation produces its own output.
4. Assign a new SmsNotification reference to n. The old object is no longer referenced by n.
5. Same source call, different receiver: select SmsNotification.send().
6. The SMS override prints the second line.

</details>
<!-- course-visual:end -->

**Run it**

```bash
javac -d out examples/NotificationDemo.java
java -cp out NotificationDemo
```

**Output:**

```text
Sending email
Sending SMS
```

The reference type is Notification, but at runtime the actual object determines which overridden send method runs.

### Example 2: ProductDescription

[ProductDescription.java](examples/ProductDescription.java)

```java
class Item {
    private final String name;
    private final int price;

    Item(String name, int price) {
        this.name = name;
        this.price = price;
    }

    @Override
    public String toString() {
        return name + " costs " + price;
    }
}

public class ProductDescription {
    public static void main(String[] args) {
        Item item = new Item("Notebook", 50);
        System.out.println(item);
    }
}
```

<!-- course-visual-example-2:start -->
**Predict before watching.** What string does printing the product request?

[**Play ProductDescription.java interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#ProductDescription)

<details>
<summary>Watch the repeating diagram</summary>

![println(item) uses the Item's toString result, Notebook costs 50.](../../assets/diagrams/12-polymorphism-example-2.svg)

println(item) uses the Item's toString result, Notebook costs 50.

</details>

<details>
<summary>Read the execution one step at a time</summary>

1. Construct one Item and initialize its final fields.
2. Store Notebook in the name field.
3. Store 50 in the final price field.
4. println needs a String representation of the Item.
5. The override builds Notebook costs 50 from the object's fields.
6. The returned String is printed.

</details>
<!-- course-visual-example-2:end -->

**Run it**

```bash
javac -d out examples/ProductDescription.java
java -cp out ProductDescription
```

**Output:**

```text
Notebook costs 50
```

toString produces a useful representation instead of the default Object representation. The final fields are initialised once in the constructor.

## Debug it

Why does adding send(String message) leave a call to send() unchanged?

<details>
<summary>Check your reasoning</summary>

Adding a parameter creates another signature. Keep the parent signature to override the original operation.

</details>

### A common mistake

An overridden method should have compatible access and return type; @Override catches accidental signature mismatches. Static methods are hidden, not dynamically overridden. A parent reference cannot call a child-only method without an appropriate type conversion.

## Try it and check

For both calls to `send()`, label the declared reference type and the actual object type. A reference declared as `Notification` can point to an `EmailNotification` and later an `SmsNotification`. Predict the output at each call. Then add `send(String subject)` and explain why that overload is a separate method from the overridden `send()`.

## Your turn

[Practice](practice.md) · [Worked solution](solution.md)

Try the practice before opening the worked solution.

## Check your understanding

<details>
<summary>Is overloading resolved at compile time or runtime?</summary>

Compile time.

</details>

<details>
<summary>Which object decides overridden instance behavior?</summary>

The actual runtime object.

</details>

---

[← Previous](../11-inheritance/README.md) · [All chapters](../../README.md) · [Next →](../13-abstraction-interfaces/README.md)
