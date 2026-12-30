# Worked solution — Decision making: if, else and switch

[← Practice](practice.md) · [← Chapter](README.md)

Print whether a delivery is free when the order amount is at least Rs. 500, otherwise print Rs. 40 delivery charge. Use 480.

**Source:** [DeliveryCharge.java](solutions/DeliveryCharge.java)

#### DeliveryCharge.java

```java
public class DeliveryCharge {
    public static void main(String[] args) {
        int orderAmount = 480;
        if (orderAmount >= 500) {
            System.out.println("Free delivery");
        } else {
            System.out.println("Delivery charge: 40");
        }
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/DeliveryCharge.java
java -cp out DeliveryCharge
```

**Output:**

```text
Delivery charge: 40
```

480 is below the boundary, so the else block runs.

Now return to the challenge and try it independently.
