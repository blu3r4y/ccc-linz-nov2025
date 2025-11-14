MIN_PACE = 5  # units per time (slowest pace)
MAX_PACE = 1  # units per time (fastest pace)


def solve(data: dict) -> str:
    cases = data["cases"]

    totals = []
    for case in cases:
        (x, y), astro, time = case
        paceseq_x = generate_sequence_from_idle(0, x)
        paceseq_y = generate_sequence_from_idle(0, y)

        time_x = compute_total_time(paceseq_x)
        time_y = compute_total_time(paceseq_y)
        assert time_x <= time
        assert time_y <= time, f"{case}"

        totals.append(f"{' '.join(map(str, paceseq_x))}")
        totals.append(f"{' '.join(map(str, paceseq_y))}\n")

    result = "\n".join(map(str, totals))
    return result


def generate_sequence_from_idle(distance: int) -> list[int]:
    seq = generate_sequence(distance)
    seq = [0] + seq + [0]
    return seq


def generate_sequence(
    distance: int,
    startpace: int = MIN_PACE,
    ramp_down: bool = True,
) -> list[int]:
    assert startpace > 0
    if distance == 0:
        return []

    if distance < 0:
        seq = generate_sequence(-distance, startpace, ramp_down)
        return [-p for p in seq]

    if distance == 1:
        return [startpace]

    paceseq = []
    budget = distance
    current_pace = startpace

    # ramp up
    while budget > (MIN_PACE - current_pace + 1) and current_pace > MAX_PACE:
        paceseq.append(current_pace)
        current_pace -= 1
        budget -= 1

    flow_budget = budget - (MIN_PACE - current_pace)
    if flow_budget > 0:
        paceseq.extend([current_pace] * flow_budget)

    # ramp down
    while current_pace < MIN_PACE:
        current_pace += 1
        paceseq.append(current_pace)

    # assert len(paceseq) == distance
    return paceseq


def compute_total_time(paceseq: list[int]) -> int:
    time = 0
    for p in paceseq:
        if p == 0:
            time += 1  # standing still
        else:
            time += abs(p)
    return time


def compute_final_position(paceseq: list[int]) -> int:
    pos = 0
    for p in paceseq:
        # p == 0: no move
        if p > 0:
            pos += 1
        elif p < 0:
            pos -= 1
    return pos
