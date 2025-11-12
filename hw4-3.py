# hw4_3.py
import sys

CAPACITY = 12 * 365  # 4380

def read_jobs(path):
    with open(path, "r") as f:
        lines = [line.strip() for line in f if line.strip()]
    n = int(lines[0])
    jobs = []
    for i in range(1, n + 1):
        p_str, d_str = lines[i].split(",")
        p, d = int(p_str), int(d_str)
        jobs.append((p, d))  # (priority, days)
    return jobs

def solve_knapsack_2d(jobs, capacity=CAPACITY):
    n = len(jobs)
    weights = [d for (p, d) in jobs]
    values  = [p * d for (p, d) in jobs]

    # dp[i][w] = best value using first i items with capacity w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    keep = [[False] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        w_i, v_i = weights[i - 1], values[i - 1]
        for w in range(capacity + 1):
            best = dp[i - 1][w]
            take_it = -1
            if w_i <= w:
                take_it = dp[i - 1][w - w_i] + v_i
            if take_it > best:
                dp[i][w] = take_it
                keep[i][w] = True
            else:
                dp[i][w] = best

    # choose best capacity (any w with max value works)
    best_w = max(range(capacity + 1), key=lambda w: dp[n][w])

    # backtrack
    chosen = []
    i, w = n, best_w
    while i > 0 and w >= 0:
        if keep[i][w]:
            chosen.append(i - 1)   # 0-based job index
            w -= weights[i - 1]
        i -= 1
    chosen.reverse()
    return chosen

def write_output(chosen, out_path="output.txt"):
    # Convert to grader IDs: +2, sort DESC
    out_ids = sorted((i for i in chosen), reverse=True)
    with open(out_path, "w") as out:
        out.write(str(len(out_ids)) + "\n")
        for jid in out_ids:
            out.write(str(jid) + "\n")

def main():
    input_path = "sample_input.txt" if len(sys.argv) < 2 else sys.argv[1]
    jobs = read_jobs(input_path)
    chosen = solve_knapsack_2d(jobs, CAPACITY)
    write_output(chosen, "output.txt")

if __name__ == "__main__":
    main()
