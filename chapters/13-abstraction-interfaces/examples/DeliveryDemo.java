interface Deliverable {
    void deliver();
}

class FoodOrder implements Deliverable {
    @Override
    public void deliver() {
        System.out.println("Deliver food");
    }
}

class BookOrder implements Deliverable {
    @Override
    public void deliver() {
        System.out.println("Deliver book");
    }
}

public class DeliveryDemo {
    public static void main(String[] args) {
        Deliverable d = new FoodOrder();
        d.deliver();
        d = new BookOrder();
        d.deliver();
    }
}
