public class SafeDivision {
    public static void main(String[] args) {
        int bill = 100;
        int people = 0;
        try {
            System.out.println(bill / people);
        } catch (ArithmeticException e) {
            System.out.println("People must be greater than zero.");
        } finally {
            System.out.println("Calculation finished.");
        }
    }
}
