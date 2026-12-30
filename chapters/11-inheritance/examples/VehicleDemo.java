class Vehicle {
    String brand;

    Vehicle(String brand) {
        this.brand = brand;
    }

    void start() {
        System.out.println(brand + " started");
    }
}

class Car extends Vehicle {
    Car(String brand) {
        super(brand);
    }

    void openBoot() {
        System.out.println("Boot opened");
    }
}

public class VehicleDemo {
    public static void main(String[] args) {
        Car car = new Car("Tata");
        car.start();
        car.openBoot();
    }
}
