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
