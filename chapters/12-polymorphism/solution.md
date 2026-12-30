# Worked solution — Polymorphism, override, Object and final

[← Practice](practice.md) · [← Chapter](README.md)

Create Payment with pay(), and CashPayment and CardPayment subclasses that override it. Use one Payment reference to demonstrate both.

**Source:** [PaymentDemo.java](solutions/PaymentDemo.java)

#### PaymentDemo.java

```java
class Payment {
    void pay() {
        System.out.println("Payment");
    }
}
class CashPayment extends Payment {
    @Override
    void pay() { System.out.println("Cash paid"); }
}
class CardPayment extends Payment {
    @Override
    void pay() { System.out.println("Card paid"); }
}

public class PaymentDemo {
    public static void main(String[] args) {
        Payment p = new CashPayment();
        p.pay();
        p = new CardPayment();
        p.pay();
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/PaymentDemo.java
java -cp out PaymentDemo
```

**Output:**

```text
Cash paid
Card paid
```

Same reference type, different runtime implementations.

Now return to the challenge and try it independently.
