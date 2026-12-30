class Product {
    private int price = 100;

    public void setPrice(int price) {
        if (price > 0) this.price = price;
    }

    public int getPrice() {
        return price;
    }
}

public class ProductDemo {
    public static void main(String[] args) {
        Product p = new Product();
        p.setPrice(-20);
        System.out.println(p.getPrice());
    }
}
