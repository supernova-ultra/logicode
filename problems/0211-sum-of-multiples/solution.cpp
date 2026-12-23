class Solution {
public:
    int sumOfMultiples(int n) {
        auto multiples = [n](int k) {
            int m = n / k;
            return k * m * (m + 1) / 2;
        };
        // Multiples of 15 are in both sums, so take them away once.
        return multiples(3) + multiples(5) - multiples(15);
    }
};
