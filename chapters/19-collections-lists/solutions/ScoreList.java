import java.util.ArrayList;
import java.util.List;

public class ScoreList {
    public static void main(String[] args) {
        List<Integer> scores = new ArrayList<>();
        scores.add(60);
        scores.add(80);
        scores.add(90);
        scores.remove(Integer.valueOf(80));
        scores.add(75);
        System.out.println(scores);
    }
}
