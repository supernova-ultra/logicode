class Solution {
    public int numBusesToDestination(int[][] routes, int source, int target) {
        if (source == target) return 0;
        Map<Integer, List<Integer>> busesAt = new HashMap<>();
        for (int b = 0; b < routes.length; b++)
            for (int stop : routes[b]) busesAt.computeIfAbsent(stop, x -> new ArrayList<>()).add(b);
        int[] dist = new int[routes.length];
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        for (int b : busesAt.getOrDefault(source, List.of())) {
            dist[b] = 1;
            queue.add(b);
        }
        Set<Integer> seenStop = new HashSet<>();
        seenStop.add(source);
        while (!queue.isEmpty()) {
            int b = queue.poll();
            for (int stop : routes[b]) {
                if (stop == target) return dist[b];
                if (!seenStop.add(stop)) continue;
                for (int nb : busesAt.get(stop)) {
                    if (dist[nb] == 0) {
                        dist[nb] = dist[b] + 1;
                        queue.add(nb);
                    }
                }
            }
        }
        return -1;
    }
}
