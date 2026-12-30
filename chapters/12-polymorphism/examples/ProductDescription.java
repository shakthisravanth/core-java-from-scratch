class Item {
    private final String name;
    private final int price;

    Item(String name, int price) {
        this.name = name;
        this.price = price;
    }

    @Override
    public String toString() {
        return name + " costs " + price;
    }
}

public class ProductDescription {
    public static void main(String[] args) {
        Item item = new Item("Notebook", 50);
        System.out.println(item);
    }
}
