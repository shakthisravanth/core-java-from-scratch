public class AgeValidation {
    static void register(int age) {
        if (age < 18) {
            throw new IllegalArgumentException("Minimum age is 18");
        }
        System.out.println("Registered");
    }
    public static void main(String[] args) {
        try {
            register(15);
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
        register(20);
    }
}
