MIN_PACE = 5  # units per time (slowest pace)
MAX_PACE = 1  # units per time (fastest pace)


def solve(data: dict) -> str:
    cases = data["cases"]

    totals = []
    for case in cases:
        (x, y), time = case
        paceseq_x = generate_pace_sequence(0, x)
        paceseq_y = generate_pace_sequence(0, y)

        time_x = compute_total_time(paceseq_x)
        time_y = compute_total_time(paceseq_y)
        assert time_x <= time
        assert time_y <= time, f"{case}"

        totals.append(f"{' '.join(map(str, paceseq_x))}")
        totals.append(f"{' '.join(map(str, paceseq_y))}\n")

    result = "\n".join(map(str, totals))
    return result


def generate_pace_sequence(startpos: int, endpos: int) -> list[int]:
    if startpos == endpos:
        return [0, 0]

    # compute reverse sequence and invert paces
    if endpos < startpos:
        seq = generate_pace_sequence(endpos, startpos)
        return [-p for p in seq]

    paceseq = []
    dist = endpos - startpos

    # handle small distances directly
    if dist == 1:
        return [0, MIN_PACE, 0]

    # we need to get from pos to endpos
    # but we can only switch pace gradually
    # so, 0 -> 5 -> 4 -> 3 -> 2 -> 1 (and back)
    # and we must end at the target location exactly!
    # (we need to plan ahead to also decelerate to 0 at the end)
    # we always start and end with 0 pace

    # maximum 'sequence length' to maintain maximum pace
    # (three elements: accelerate, maintain, decelerate)
    len_flow = dist // 3

    # special case for distance 9 to optimize pace changes
    if dist == 9:
        len_flow = 1

    # remaining 'sequence length' for ramping up and down
    len_ramps = dist - len_flow
    if len_ramps % 2 != 0:
        # correct to have even ramp lengths
        len_ramps += 1
        len_flow -= 1

    # cut-off ramp if too long
    if len_ramps // 2 > MIN_PACE:
        len_ramps = MIN_PACE * 2
        len_flow = dist - len_ramps

    # sequence lengths
    a, b, c = len_ramps // 2, len_flow, len_ramps // 2

    assert 1 <= a <= MIN_PACE
    assert 0 <= b
    assert 1 <= c <= MIN_PACE

    # stand still, then ramp up
    paceseq.append(0)
    for i in range(a):
        pace = MIN_PACE - i
        paceseq.append(pace)

    # maintain pace
    paceseq.extend([max(MIN_PACE - a, MAX_PACE)] * b)

    # ramp down, then stand still
    for i in range(c - 1, -1, -1):
        pace = MIN_PACE - i
        paceseq.append(pace)
    paceseq.append(0)

    assert len(paceseq) == a + b + c + 2
    assert len(paceseq) == dist + 2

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
