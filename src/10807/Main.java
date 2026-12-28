import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.util.Arrays;
import java.util.StringTokenizer;
import java.util.stream.IntStream;

// https://acmicpc.net/problem/10807
public class Main {
    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        BufferedWriter bw = new BufferedWriter(new OutputStreamWriter(System.out));

        int N = Integer.parseInt(br.readLine());
        StringTokenizer st = new StringTokenizer(br.readLine());
        int v = Integer.parseInt(br.readLine());

        int count = (int) Arrays.stream(
                IntStream.generate(
                        () ->Integer.parseInt(st.nextToken())
                ).limit(N).toArray()).filter(i->i==v).count();
        bw.write(Integer.toString(count));
        bw.flush();
        bw.close();
    }
}
