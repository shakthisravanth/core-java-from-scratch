public class WrapperDemo {
    public static void main(String[] args) {
        int marks = 85;
        Integer boxed = marks;
        int again = boxed;
        int parsed = Integer.parseInt("42");
        System.out.println(boxed);
        System.out.println(again + parsed);
    }
}
