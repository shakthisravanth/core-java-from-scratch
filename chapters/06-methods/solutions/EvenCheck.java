public class EvenCheck {
    static boolean isEven(int number) {
        return number % 2 == 0;
    }

    public static void main(String[] args) {
        System.out.println(isEven(12));
        System.out.println(isEven(7));
    }
}
