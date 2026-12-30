import java.util.LinkedHashMap;
import java.util.Map;

public class WordFrequency {
    public static void main(String[] args) {
        String[] words = {"java", "python", "java", "sql"};
        Map<String, Integer> count = new LinkedHashMap<>();
        for (String word : words) {
            int old = count.getOrDefault(word, 0);
            count.put(word, old + 1);
        }
        for (Map.Entry<String, Integer> entry : count.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }
    }
}
