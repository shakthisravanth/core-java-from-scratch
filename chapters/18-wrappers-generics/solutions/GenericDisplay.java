public class GenericDisplay {
    static <T> void display(T value) {
        System.out.println(value);
    }
    public static void main(String[] args) {
        display("Anu");
        display(88);
    }
}
