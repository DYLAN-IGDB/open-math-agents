// g++ -O3 -std=c++17 a136863_sparse.cpp -o a136863_sparse
// One thread. Optional arguments: number of nonzero digits, maximum exponent.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

constexpr int max_digits = 7;
constexpr int max_events = max_digits * (max_digits + 1) / 2;
struct Term { int pos, value; };
struct Events {
    std::array<Term, max_events> items;
    int count = 0;
};

bool allowed(int digit) {
    return digit == 0 || digit == 1 || digit == 4 || digit == 7;
}

// Add 2*d*v shifted by p places and d*d shifted by 2*p.
Events append_square(const Events& square, const std::vector<Term>& input, int p, int d) {
    std::array<Term, max_digits> added;
    int added_count = 0;
    for (Term q : input) added[added_count++] = {q.pos + p, 2 * d * q.value};
    int square_position = added_count;
    while (square_position > 0 && added[square_position-1].pos > 2*p) {
        added[square_position] = added[square_position-1];
        --square_position;
    }
    added[square_position] = {2*p, d*d};
    ++added_count;
    int i = 0, j = 0;
    Events result;
    while (i < square.count || j < added_count) {
        if (j == added_count || (i < square.count && square.items[i].pos < added[j].pos)) {
            result.items[result.count++] = square.items[i++];
        } else if (i == square.count || added[j].pos < square.items[i].pos) {
            result.items[result.count++] = added[j++];
        } else {
            result.items[result.count++] = {added[j].pos, square.items[i].value + added[j].value};
            ++i;
            ++j;
        }
    }
    return result;
}

// Capture normalized nonzero digits up to and including the first forbidden digit.
// Across a gap with zero carry, skip directly to the next nonzero raw column.
struct DigitPrefix {
    std::array<Term, 3 * max_events> items;
    int count = 0;
    int first_bad = -1;
};
DigitPrefix read_square(const Events& raw) {
    DigitPrefix digits;
    int carry = 0, pos = 0, next = 0;
    while (next < raw.count || carry) {
        if (!carry) pos = raw.items[next].pos;
        if (next < raw.count && raw.items[next].pos == pos) {
            carry += raw.items[next++].value;
        }
        const int digit = carry % 10;
        carry /= 10;
        if (digit != 0) digits.items[digits.count++] = {pos, digit};
        if (!allowed(digit)) {
            digits.first_bad = pos;
            break;
        }
        ++pos;
    }
    return digits;
}

struct Search {
    int slots, bound;
    std::vector<Term> input{{0, 1}};
    std::array<std::uint64_t, max_digits + 1> visits{};
    std::uint64_t checked = 0;

    void print_solution(int p, int d) {
        std::string decimal(p+1, '0');
        for (Term t : input) decimal[p-t.pos] = char('0'+t.value);
        decimal[0] = char('0'+d);
        std::cout << "solution " << decimal << '\n';
    }

    void visit(const Events& raw) {
        const int have = static_cast<int>(input.size());
        ++visits[have];
        const int top = input.back().pos;
        const auto old = read_square(raw);
        if (have == slots - 1) {
            // Leading 7 is impossible. For leading 1 or 4 the new position
            // must equal the first forbidden digit of the truncated square.
            const int p = old.first_bad;
            if (p <= top || p > bound) return;
            const int old_digit = old.items[old.count-1].value;
            for (int d : {1, 4}) {
                if (!allowed((old_digit + 2*d) % 10)) continue;
                ++checked;
                if (read_square(append_square(raw,input,p,d)).first_bad == -1) print_solution(p,d);
            }
            return;
        }
        int last = bound - (slots-have-1);
        if (old.first_bad >= 0) last = std::min(last,old.first_bad);
        int j = 0;
        for (int p = top+1; p <= last; ++p) {
            while (j < old.count && old.items[j].pos < p) ++j;
            const int old_digit = j < old.count && old.items[j].pos == p ? old.items[j].value : 0;
            for (int d : {1, 4, 7}) {
                if (!allowed((old_digit + 2*d) % 10)) continue;
                const auto child = append_square(raw,input,p,d);
                input.push_back({p,d});
                visit(child);
                input.pop_back();
            }
        }
    }
};

struct ConflictSearch {
    int slots, bound;
    std::vector<Term> input{{0, 1}};
    int first_positive_position = 0;
    std::uint64_t visited = 0, checked = 0;

    bool available(int p) const {
        if (p <= first_positive_position || p > bound) return false;
        return std::none_of(input.begin(), input.end(), [p](Term x){ return x.pos == p; });
    }

    std::size_t insertion_index(int p) const {
        return std::lower_bound(input.begin(), input.end(), p,
            [](Term term, int position){ return term.pos < position; }) - input.begin();
    }

    void try_digit(const Events& base, int p, int d) {
        const auto child = append_square(base, input, p, d);
        if (static_cast<int>(input.size()) + 1 == slots) {
            ++checked;
            if (read_square(child).first_bad != -1) return;
        }
        const auto idx = insertion_index(p);
        input.insert(input.begin()+idx, {p,d});
        visit(child);
        input.erase(input.begin()+idx);
    }

    void visit(const Events& base) {
        ++visited;
        const int left = slots - static_cast<int>(input.size());
        const int bad = read_square(base).first_bad;
        if (left == 0) {
            if (bad != -1) return;
            std::string value(input.back().pos+1, '0');
            for (Term q : input) value[value.size()-1-q.pos] = char('0'+q.value);
            std::cout << "solution " << value << '\n';
            return;
        }
        if (bad == -1) {
            for (int p=first_positive_position+1; p<=bound; ++p)
                if (available(p))
                    for (int d : {1,4,7}) try_digit(base,p,d);
            return;
        }

        // A missing raw-product event must occur at bad, bad-1, bad-2 or bad-3.
        // Enumerate single new exponents first, including diagonal pair events.
        std::array<int, 4*(max_digits+1)> single_positions;
        int count = 0;
        auto already_listed = [&](int p) {
            return std::find(single_positions.begin(), single_positions.begin()+count, p)
                != single_positions.begin()+count;
        };
        auto list_position = [&](int p) {
            if (available(p) && !already_listed(p)) single_positions[count++] = p;
        };
        for (int col=std::max(0,bad-3); col<=bad; ++col) {
            for (Term q : input) list_position(col-q.pos);
            if (col % 2 == 0) list_position(col/2);
        }
        for (int i=0; i<count; ++i)
            for (int d : {1,4,7}) try_digit(base,single_positions[i],d);

        // The remaining possibility is a pair of distinct missing exponents.
        if (left < 2) return;
        for (int col=std::max(0,bad-3); col<=bad; ++col) {
            for (int p=std::max(first_positive_position+1,col-bound); 2*p<col; ++p) {
                const int q = col-p;
                if (!available(p) || !available(q) || already_listed(p) || already_listed(q)) continue;
                for (int d : {1,4,7}) {
                    const auto child = append_square(base,input,p,d);
                    const auto idx = insertion_index(p);
                    input.insert(input.begin()+idx, {p,d});
                    for (int f : {1,4,7}) try_digit(child,q,f);
                    input.erase(input.begin()+idx);
                }
            }
        }
    }

    void run() {
        for (int a=1; a<=bound-slots+2; ++a) {
            first_positive_position = a;
            input = {{0,1},{a,7}};
            Events seed;
            seed.count = 3;
            seed.items[0] = {0,1};
            seed.items[1] = {a,14};
            seed.items[2] = {2*a,49};
            visit(seed);
        }
        std::cout << "digits=" << slots << " bound=" << bound
                  << " visited=" << visited << " terminal_checked=" << checked << '\n';
    }
};

int main(int argc, char** argv) {
    const int s = argc > 1 ? std::stoi(argv[1]) : 6;
    if (s < 2 || s > max_digits) throw std::invalid_argument("nonzero digits must be in 2..7");
    const int k = s-1, theorem_bound = 4*k*(1 << (k-1));
    const int bound = argc > 2 ? std::stoi(argv[2]) : theorem_bound;
    if (bound < k || bound > theorem_bound) throw std::invalid_argument("exponent bound outside tested range");
    if (s == 7 || (argc > 3 && std::string(argv[3]) == "conflict")) {
        ConflictSearch search{s,bound};
        search.input.reserve(max_digits);
        search.run();
        return 0;
    }
    Search search{s,bound};
    search.input.reserve(max_digits);
    Events seed;
    seed.items[seed.count++] = {0,1};
    const auto start = std::chrono::steady_clock::now();
    search.visit(seed);
    const auto seconds = std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::cout << "digits=" << s << " bound=" << bound << " prefix_counts=";
    for (int i = 1; i < s; ++i) std::cout << (i == 1 ? "" : ",") << search.visits[i];
    std::cout << " terminal_checked=" << search.checked << " seconds=" << seconds << '\n';
}
