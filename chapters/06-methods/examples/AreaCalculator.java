public class AreaCalculator {
    static int area(int side) {
        return side * side;
    }

    static int area(int length, int width) {
        return length * width;
    }

    public static void main(String[] args) {
        System.out.println(area(5));
        System.out.println(area(5, 3));
    }
}
