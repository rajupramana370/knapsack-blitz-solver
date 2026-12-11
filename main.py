"""Exact 0/1 knapsack solver, tuned for the four bounded case shapes.

Reads the single batch file in /input and writes one answer per case to
/output.  Per case it picks the cheapest exact method: the plain sum when
every usable item fits, a capacity DP, a value DP, or meet in the middle
for small item counts with huge weights and values.
"""

from bisect import bisect_right
from os import listdir


def solve_capacity(items, capacity):
    """DP over capacities; items sorted by weight so the live prefix of
    the table (bounded by the weight seen so far) stays short early."""
    items.sort()
    dp = [0] * (capacity + 1)
    reach = 0
    for weight, value in items:
        if reach < capacity:
            # Capacities past the weight seen so far hold the same best
            # value as that weight; carry it forward so dp stays the
            # non-decreasing "best within c" table the update relies on.
            grown = reach + weight
            if grown > capacity:
                grown = capacity
            dp[reach + 1:grown + 1] = [dp[reach]] * (grown - reach)
            reach = grown
        # dp[c] = max(dp[c], dp[c - weight] + value) for c in weight..reach,
        # reading the previous row through the zip offset.
        dp[weight:reach + 1] = [
            old if old >= (taken := prev + value) else taken
            for old, prev in zip(dp[weight:reach + 1], dp)
        ]
    return dp[capacity]


def solve_value(items, capacity, total_value):
    """DP over values: dp[v] = least weight achieving value v."""
    items.sort(key=lambda item: item[1])
    inf = capacity + 1
    dp = [inf] * (total_value + 1)
    dp[0] = 0
    reach = 0
    for weight, value in items:
        reach += value
        dp[value:reach + 1] = [
            old if old <= (taken := prev + weight) else taken
            for old, prev in zip(dp[value:reach + 1], dp)
        ]
    for value in range(total_value, -1, -1):
        if dp[value] <= capacity:
            return value
    return 0


def _subsets(items, capacity):
    subs = [(0, 0)]
    for weight, value in items:
        subs += [
            (new_w, taken_v + value)
            for taken_w, taken_v in subs
            if (new_w := taken_w + weight) <= capacity
        ]
    return subs


def _pareto(subs):
    """Drop subsets another subset beats on both weight and value."""
    subs.sort()
    weights = []
    values = []
    best = -1
    for weight, value in subs:
        if value > best:
            weights.append(weight)
            values.append(value)
            best = value
    return weights, values


def solve_middle(items, capacity):
    # Heaviest first: branches overflow the capacity sooner, so the
    # intermediate subset lists stay smaller.
    items.sort(reverse=True)
    half = len(items) // 2
    left_w, left_v = _pareto(_subsets(items[:half], capacity))
    right_w, right_v = _pareto(_subsets(items[half:], capacity))
    if len(left_w) > len(right_w):
        left_w, left_v, right_w, right_v = right_w, right_v, left_w, left_v
    best = 0
    for weight, value in zip(left_w, left_v):
        idx = bisect_right(right_w, capacity - weight) - 1
        total = value + right_v[idx]
        if total > best:
            best = total
    return best


def trim_by_weight(items, capacity):
    """At most capacity // w items of weight w can be taken, so only the
    most valuable ones of each weight can matter."""
    groups = {}
    for weight, value in items:
        group = groups.get(weight)
        if group is None:
            groups[weight] = [value]
        else:
            group.append(value)
    trimmed = []
    for weight, values in groups.items():
        keep = capacity // weight
        if len(values) > keep:
            values.sort(reverse=True)
            del values[keep:]
        trimmed += [(weight, value) for value in values]
    return trimmed


def solve_case(items, capacity):
    total_weight = 0
    total_value = 0
    for weight, value in items:
        total_weight += weight
        total_value += value
    if total_weight <= capacity:
        return total_value
    count = len(items)
    if count > 4 * capacity and capacity < 100000:
        items = trim_by_weight(items, capacity)
        count = len(items)
        total_value = sum(value for _, value in items)
    capacity_cost = count * capacity
    value_cost = count * total_value
    middle_cost = (1 << ((count + 1) // 2)) * 24 if count <= 34 else None
    if middle_cost is not None and middle_cost <= capacity_cost \
            and middle_cost <= value_cost:
        return solve_middle(items, capacity)
    if value_cost < capacity_cost:
        return solve_value(items, capacity, total_value)
    return solve_capacity(items, capacity)


def main():
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as handle:
        numbers = list(map(int, handle.read().split()))
    answers = []
    pos = 1
    for _ in range(numbers[0]):
        count = numbers[pos]
        capacity = numbers[pos + 1]
        pos += 2
        items = []
        append = items.append
        for _ in range(count):
            weight = numbers[pos]
            value = numbers[pos + 1]
            pos += 2
            if weight <= capacity and value:
                append((weight, value))
        answers.append(str(solve_case(items, capacity)) if items else "0")
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as handle:
        handle.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
