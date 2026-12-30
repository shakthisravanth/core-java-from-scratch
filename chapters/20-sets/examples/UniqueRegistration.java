import java.util.LinkedHashSet;
import java.util.Set;

public class UniqueRegistration {
    public static void main(String[] args) {
        Set<String> ids = new LinkedHashSet<>();
        System.out.println(ids.add("S101"));
        System.out.println(ids.add("S102"));
        System.out.println(ids.add("S101"));
        System.out.println(ids);
        System.out.println("Count: " + ids.size());
    }
}
