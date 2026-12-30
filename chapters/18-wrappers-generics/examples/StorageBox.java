class Box<T> {
    private T value;
    void put(T value) { this.value = value; }
    T get() { return value; }
}

public class StorageBox {
    public static void main(String[] args) {
        Box<String> name = new Box<>();
        name.put("Anu");
        Box<Integer> marks = new Box<>();
        marks.put(90);
        System.out.println(name.get());
        System.out.println(marks.get());
    }
}
