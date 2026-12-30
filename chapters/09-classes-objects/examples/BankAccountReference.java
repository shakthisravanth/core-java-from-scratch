class Account {
    int balance;

    Account(int balance) {
        this.balance = balance;
    }

    void deposit(int amount) {
        balance += amount;
    }
}

public class BankAccountReference {
    public static void main(String[] args) {
        Account a = new Account(100);
        Account b = a;
        b.deposit(50);
        System.out.println(a.balance);
    }
}
