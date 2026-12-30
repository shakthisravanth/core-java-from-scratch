# Worked solution — Abstraction and interfaces

[← Practice](practice.md) · [← Chapter](README.md)

Define Printable with print(), implement Receipt, and call it through a Printable reference.

**Source:** [PrintReceipt.java](solutions/PrintReceipt.java)

#### PrintReceipt.java

```java
interface Printable {
    void print();
}
class Receipt implements Printable {
    public void print() {
        System.out.println("Receipt printed");
    }
}
public class PrintReceipt {
    public static void main(String[] args) {
        Printable receipt = new Receipt();
        receipt.print();
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/PrintReceipt.java
java -cp out PrintReceipt
```

**Output:**

```text
Receipt printed
```

Printable is the contract; Receipt supplies the implementation.

Now return to the challenge and try it independently.
