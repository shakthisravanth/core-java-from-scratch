import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;

public class DescendingScores {
    public static void main(String[] args) {
        List<Integer> marks = new ArrayList<>(Arrays.asList(78, 45, 90, 60));
        Collections.sort(marks, Collections.reverseOrder());
        System.out.println(marks);
    }
}
