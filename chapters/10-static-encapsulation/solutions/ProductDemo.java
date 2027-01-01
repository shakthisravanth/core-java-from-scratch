class Product {
    private int price;

    Product(int price) {
        if (price <= 0) throw new IllegalArgumentException("Price must be positive.");
        this.price = price;
    }

    public void setPrice(int price) {
        if (price > 0) this.price = price;
    }

    public int getPrice() {
        return price;
    }
}

public class ProductDemo {
    public static void main(String[] args) {
        Product p = new Product(100);
        p.setPrice(-20);
        System.out.println(p.getPrice());
    }
}
