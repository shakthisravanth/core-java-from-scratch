class Payment {
    void pay() {
        System.out.println("Payment");
    }
}
class CashPayment extends Payment {
    @Override
    void pay() { System.out.println("Cash paid"); }
}
class CardPayment extends Payment {
    @Override
    void pay() { System.out.println("Card paid"); }
}

public class PaymentDemo {
    public static void main(String[] args) {
        Payment p = new CashPayment();
        p.pay();
        p = new CardPayment();
        p.pay();
    }
}
