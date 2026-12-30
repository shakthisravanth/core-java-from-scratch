public class PassCount {
    public static void main(String[] args) {
        int[] marks = {30, 40, 78, 25, 90};
        int passed = 0;
        for (int mark : marks) {
            if (mark >= 40) passed++;
        }
        System.out.println("Passed: " + passed);
    }
}
