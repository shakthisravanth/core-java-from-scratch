# Worked solution — Maps: key-value pairs and frequency

[← Practice](practice.md) · [← Chapter](README.md)

Store three product prices using a TreeMap so product names display in sorted order.

**Source:** [ProductPrices.java](solutions/ProductPrices.java)

#### ProductPrices.java

```java
import java.util.Map;
import java.util.TreeMap;

public class ProductPrices {
    public static void main(String[] args) {
        Map<String, Integer> prices = new TreeMap<>();
        prices.put("Tea", 20);
        prices.put("Coffee", 40);
        prices.put("Milk", 30);
        for (Map.Entry<String, Integer> item : prices.entrySet()) {
            System.out.println(item.getKey() + ": " + item.getValue());
        }
    }
}
```

**Run from this chapter's folder:**

```bash
javac -d out solutions/ProductPrices.java
java -cp out ProductPrices
```

**Output:**

```text
Coffee: 40
Milk: 30
Tea: 20
```

TreeMap orders keys naturally, so names appear alphabetically.

Now return to the challenge and try it independently.
