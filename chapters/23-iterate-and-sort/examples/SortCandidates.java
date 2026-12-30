import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

class Candidate implements Comparable<Candidate> {
    String name;
    int marks;
    Candidate(String name, int marks) {
        this.name = name;
        this.marks = marks;
    }
    @Override
    public int compareTo(Candidate other) {
        return name.compareTo(other.name);
    }
    @Override
    public String toString() {
        return name + ": " + marks;
    }
}

public class SortCandidates {
    public static void main(String[] args) {
        List<Candidate> candidates = new ArrayList<>();
        candidates.add(new Candidate("Ravi", 90));
        candidates.add(new Candidate("Anu", 85));
        Collections.sort(candidates);
        System.out.println(candidates);
        Comparator<Candidate> byMarks = (a, b) -> Integer.compare(b.marks, a.marks);
        candidates.sort(byMarks);
        System.out.println(candidates);
    }
}
