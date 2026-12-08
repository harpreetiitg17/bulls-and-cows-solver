class Solution {
public:
    string getHint(string secret, string guess) {
        int bulls = 0, cows = 0, balance[10] = {0};
        for (size_t i = 0; i < secret.size(); i++) {
            int s = secret[i] - '0', g = guess[i] - '0';
            if (s == g) {
                bulls++;
                continue;
            }
            if (balance[s] < 0) cows++;
            if (balance[g] > 0) cows++;
            balance[s]++;
            balance[g]--;
        }
        return to_string(bulls) + "A" + to_string(cows) + "B";
    }
};
