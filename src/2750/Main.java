import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.stream.IntStream;

// https://acmicpc.net/problem/2750
public class Main {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        int n = Integer.parseInt(br.readLine());
//        IntStream.generate(
//                () -> {
//                    try {
//                        return Integer.parseInt(br.readLine());
//                    } catch (IOException e) {
//                        throw new RuntimeException(e);
//                    }
//                }
//        ).limit(n).sorted().forEach(System.out::println);

        br.lines()
                .mapToInt(Integer::parseInt)
                .limit(n)
                .sorted()
                .forEach(System.out::println);
    }
}
