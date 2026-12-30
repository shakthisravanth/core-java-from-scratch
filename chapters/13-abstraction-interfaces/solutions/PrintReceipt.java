interface Printable {
    void print();
}
class Receipt implements Printable {
    public void print() {
        System.out.println("Receipt printed");
    }
}
public class PrintReceipt {
    public static void main(String[] args) {
        Printable receipt = new Receipt();
        receipt.print();
    }
}
