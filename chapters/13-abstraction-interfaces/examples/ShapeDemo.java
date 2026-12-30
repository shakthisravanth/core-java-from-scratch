abstract class Shape {
    abstract int area();

    void display() {
        System.out.println("Area: " + area());
    }
}

class Square extends Shape {
    private int side;

    Square(int side) {
        this.side = side;
    }

    @Override
    int area() {
        return side * side;
    }
}

public class ShapeDemo {
    public static void main(String[] args) {
        Shape shape = new Square(4);
        shape.display();
    }
}
