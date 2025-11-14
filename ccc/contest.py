def solve(data: dict) -> str:
    seqs = data["seqs"]

    totals = []
    for seq in seqs:
        total_time = compute_total_time(seq)
        final_position = compute_final_position(seq)
        totals.append(f"{final_position} {total_time}")

    result = "\n".join(map(str, totals))
    return result


def compute_total_time(seq: list[int]) -> int:
    time = 0
    for s in seq:
        if s == 0:
            time += 1
        else:
            time += abs(s)
    return time


def compute_final_position(seq: list[int]) -> int:
    pos = 0
    for s in seq:
        if s > 0:
            pos += 1
        elif s < 0:
            pos -= 1
    return pos
