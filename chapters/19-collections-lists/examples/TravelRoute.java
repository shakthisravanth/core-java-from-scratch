import java.util.LinkedList;
import java.util.List;

public class TravelRoute {
    public static void main(String[] args) {
        List<String> stops = new LinkedList<>();
        stops.add("Home");
        stops.add("College");
        stops.add(1, "Bus stop");
        for (String stop : stops) {
            System.out.println(stop);
        }
        System.out.println(stops.contains("College"));
    }
}
