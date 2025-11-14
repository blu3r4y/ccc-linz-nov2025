def solve(data: dict) -> str:
    seqs = data["seqs"]
    
    totals = [sum(seq) for seq in seqs]
    result = "\n".join(map(str, totals))
    return result
