class Wallet {
    private int balance = 100;

    public boolean deposit(int amount) {
        if (amount <= 0 || amount > Integer.MAX_VALUE - balance) return false;
        balance += amount;
        return true;
    }

    public boolean withdraw(int amount) {
        if (amount <= 0 || amount > balance) return false;
        balance -= amount;
        return true;
    }

    public int getBalance() {
        return balance;
    }
}

public class WalletDemo {
    public static void main(String[] args) {
        Wallet wallet = new Wallet();
        wallet.deposit(50);
        System.out.println(wallet.withdraw(200));
        System.out.println(wallet.withdraw(30));
        System.out.println(wallet.getBalance());
    }
}
