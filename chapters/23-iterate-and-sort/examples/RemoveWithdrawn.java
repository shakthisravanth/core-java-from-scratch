import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.Iterator;
import java.util.List;

public class RemoveWithdrawn {
    public static void main(String[] args) {
        List<String> names = new ArrayList<>(Arrays.asList("Ravi", "Anu", "Meera"));
        Iterator<String> it = names.iterator();
        while (it.hasNext()) {
            if (it.next().equals("Ravi")) {
                it.remove();
            }
        }
        Collections.sort(names);
        System.out.println(names);
    }
}
