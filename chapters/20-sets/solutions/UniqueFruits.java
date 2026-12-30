import java.util.LinkedHashSet;
import java.util.Set;

public class UniqueFruits {
    public static void main(String[] args) {
        Set<String> fruits = new LinkedHashSet<>();
        fruits.add("apple");
        fruits.add("banana");
        fruits.add("apple");
        fruits.add("mango");
        System.out.println(fruits);
    }
}
