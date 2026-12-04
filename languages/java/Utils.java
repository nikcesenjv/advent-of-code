import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.function.Function;
import java.util.regex.Pattern;

/** Small parsing helpers for puzzle inputs (Java twin of languages/python/utils.py). */
final class Utils {
    // {row, col} offsets
    static final int[][] DIRS4 = {{-1, 0}, {0, 1}, {1, 0}, {0, -1}}; // up, right, down, left
    static final int[][] DIRS8 = {{-1, 0}, {0, 1}, {1, 0}, {0, -1}, {-1, 1}, {1, 1}, {1, -1}, {-1, -1}};

    private static final Pattern NUMBER = Pattern.compile("-?\\d+");

    private Utils() {}

    private static String normalize(String data) {
        return data.replace("\r\n", "\n").replaceAll("^\n+|\n+$", "");
    }

    /** Non-trailing-blank lines of the input. */
    static List<String> lines(String data) {
        return List.of(normalize(data).split("\n"));
    }

    /** All (possibly negative) integers found in {@code text}. */
    static List<Long> ints(String text) {
        List<Long> result = new ArrayList<>();
        NUMBER.matcher(text).results().forEach(m -> result.add(Long.parseLong(m.group())));
        return result;
    }

    /** How often each integer occurs in {@code text}, in order of first appearance. */
    static Map<Long, Integer> counter(String text) {
        Map<Long, Integer> counts = new LinkedHashMap<>();
        for (long n : ints(text)) {
            counts.merge(n, 1, Integer::sum);
        }
        return counts;
    }

    /** Input as a 2D array of characters, indexed {@code g[row][col]}. */
    static char[][] grid(String data) {
        return lines(data).stream().map(String::toCharArray).toArray(char[][]::new);
    }

    /** Blocks separated by blank lines. */
    static List<String> paragraphs(String data) {
        return List.of(normalize(data).split("\n\n"));
    }

    /** True if (row, col) lies inside the rectangular grid {@code g}. */
    static boolean inBounds(char[][] g, int row, int col) {
        return row >= 0 && row < g.length && col >= 0 && col < g[0].length;
    }

    /** Read the input, parse it and print the requested part's answer (null = not implemented). */
    static <T> void run(String[] args, Function<String, T> parse,
                        Function<T, Object> part1, Function<T, Object> part2) throws IOException {
        T data = parse.apply(new String(System.in.readAllBytes(), StandardCharsets.UTF_8));
        boolean second = args.length > 0 && args[0].equals("2");
        Object answer = (second ? part2 : part1).apply(data);
        if (answer != null) {
            System.out.println(answer);
        }
    }
}
