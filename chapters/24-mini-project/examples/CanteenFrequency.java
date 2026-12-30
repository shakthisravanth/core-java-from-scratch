import java.util.LinkedHashMap;
import java.util.Map;
public class CanteenFrequency {
    public static void main(String[] args) {
        String[] orders = {"Tea", "Coffee", "Tea", "Juice"};
        Map<String, Integer> counts = new LinkedHashMap<>();
        for (String order : orders) {
            counts.put(order, counts.getOrDefault(order, 0) + 1);
        }
        for (Map.Entry<String, Integer> entry : counts.entrySet()) {
            System.out.println(entry.getKey() + " x " + entry.getValue());
        }
    }
}
