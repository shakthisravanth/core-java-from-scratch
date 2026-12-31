# 12. Polymorphism, override, Object and final

[← Inheritance and super](../11-inheritance/README.md) · [Course index](../../README.md) · [Abstraction and interfaces →](../13-abstraction-interfaces/README.md)

## Let's understand it first

Different notification types send messages in different ways. An email notification and an SMS notification both send, but the actual work is different. One common reference type can represent either kind of notification.

<!-- course-visual:start -->
**Predict before watching.** Which implementation handles each notification?

<details>
<summary>Watch NotificationDemo.java step by step</summary>

![n first refers to EmailNotification, then SmsNotification. The same send() call executes different methods.](../../assets/diagrams/12-polymorphism.svg)

n first refers to EmailNotification, then SmsNotification. The same send() call executes different methods.

</details>

[Open the offline player file](../../docs/index.html#NotificationDemo) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual:end -->

### Same operation, different implementation

**Method overloading:** same method name, different parameter lists; the compiler resolves a matching overload.

**Method overriding:** a subclass supplies an implementation of an inherited instance method with a compatible signature. Java selects the appropriate overridden instance method at runtime based on the actual object. Use @Override so the compiler checks your intention.

A parent-type reference can point to a child object. It can invoke operations visible through the declared type, while overridden behavior is chosen from the actual object.

### Object and final

Every ordinary class ultimately inherits from Object. toString returns a textual representation. When printing an object through println, Java normally uses its string representation.

final on a variable/reference prevents reassignment after initialisation (it does not necessarily make the referenced object's contents immutable). A final method cannot be overridden. A final class cannot be subclassed.

---

## Learn by writing code

Read the program once. Predict what it will print, run it, then change a value and run it again.

### Example 1: NotificationDemo

**Source:** [NotificationDemo.java](examples/NotificationDemo.java)

#### NotificationDemo.java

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

**Run from this chapter's folder:**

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

**Source:** [ProductDescription.java](examples/ProductDescription.java)

<!-- course-visual-example-2:start -->
**Predict before watching.** What string does printing the product request?

<details>
<summary>Watch ProductDescription.java step by step</summary>

![println(item) uses the Item's toString result, Notebook costs 50.](../../assets/diagrams/12-polymorphism-example-2.svg)

println(item) uses the Item's toString result, Notebook costs 50.

</details>

[Open the offline player file](../../docs/index.html#ProductDescription) · [How to play](../../START_HERE.md#animation-controls)
<!-- course-visual-example-2:end -->

#### ProductDescription.java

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

**Run from this chapter's folder:**

```bash
javac -d out examples/ProductDescription.java
java -cp out ProductDescription
```

**Output:**

```text
Notebook costs 50
```

toString produces a useful representation instead of the default Object representation. The final fields are initialised once in the constructor.

## A common mistake

An overridden method should have compatible access and return type; @Override catches accidental signature mismatches. Static methods are hidden, not dynamically overridden. A parent reference cannot call a child-only method without an appropriate type conversion.

## Your turn

[Open the practice and challenge](practice.md). Try writing the program before looking at the solution.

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

[← Inheritance and super](../11-inheritance/README.md) · [Course index](../../README.md) · [Abstraction and interfaces →](../13-abstraction-interfaces/README.md)
