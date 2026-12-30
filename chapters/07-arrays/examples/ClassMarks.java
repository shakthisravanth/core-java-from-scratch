public class ClassMarks {
    public static void main(String[] args) {
        int[] marks = {78, 90, 65, 82};
        int max = marks[0];
        int sum = 0;
        for (int mark : marks) {
            sum += mark;
            if (mark > max) {
                max = mark;
            }
        }
        System.out.println("Highest: " + max);
        System.out.println("Average: " + (double) sum / marks.length);
    }
}
