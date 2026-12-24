import os

BIT = [1 << i for i in range(40)]


def solve_one(U, masks):
    full = (1 << U) - 1
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    masks = sorted({m for m in masks if m}, key=int.bit_count, reverse=True)
    if masks[0] == full:
        return 1
    keep = []
    for m in masks:
        for k in keep:
            if m & ~k == 0:
                break
        else:
            keep.append(m)
    masks = keep
    sizes = [m.bit_count() for m in masks]
    maxsize = sizes[0]
    cand = [[] for _ in range(U)]
    eunion = [0] * U
    set_elems = []
    for idx, m in enumerate(masks):
        els = []
        x = m
        while x:
            lsb = x & -x
            e = lsb.bit_length() - 1
            cand[e].append(idx)
            eunion[e] |= m
            els.append(e)
            x ^= lsb
        set_elems.append(els)
    counts0 = [len(c) for c in cand]
    order = sorted(range(U), key=counts0.__getitem__)
    pack_order = [(BIT[e], eunion[e]) for e in order]

    unc = full
    ub = 0
    while unc:
        best = 0
        bestg = -1
        for m in masks:
            g = (m & unc).bit_count()
            if g > bestg:
                bestg = g
                best = m
        unc &= ~best
        ub += 1

    lb = (U + maxsize - 1) // maxsize
    s = 0
    t = 0
    while s < U:
        s += sizes[t]
        t += 1
    if t > lb:
        lb = t
    blocked = 0
    pack = 0
    for b, eu in pack_order:
        if not blocked & b:
            pack += 1
            blocked |= eu
    if pack > lb:
        lb = pack
    if lb >= ub:
        return ub

    def dfs(unc, k, banned, counts):
        while True:
            if not unc:
                return True
            if k == 0:
                return False
            bits = unc.bit_count()
            if bits > k * maxsize:
                return False
            if k == 1:
                for idx, m in enumerate(masks):
                    if not (banned >> idx) & 1 and m & unc == unc:
                        return True
                return False
            e_best = -1
            c_best = 100
            x = unc
            while x:
                lsb = x & -x
                e = lsb.bit_length() - 1
                x ^= lsb
                c = counts[e]
                if c < c_best:
                    c_best = c
                    e_best = e
                    if c <= 1:
                        break
            if c_best == 0:
                return False
            if c_best == 1:
                for idx in cand[e_best]:
                    if not (banned >> idx) & 1:
                        unc &= ~masks[idx]
                        k -= 1
                        break
                continue
            blocked = 0
            pack = 0
            for b, eu in pack_order:
                if unc & b and not blocked & b:
                    pack += 1
                    if pack > k:
                        return False
                    blocked |= eu
            need = bits - (k - 1) * maxsize
            cands = []
            for idx in cand[e_best]:
                if (banned >> idx) & 1:
                    continue
                g = (masks[idx] & unc).bit_count()
                if g >= need:
                    cands.append((g, idx))
            if not cands:
                return False
            cands.sort(reverse=True)
            kept = []
            for pos, (g, idx) in enumerate(cands):
                mi = masks[idx] & unc
                dominated = False
                for pos2, (g2, idx2) in enumerate(cands):
                    if pos2 == pos:
                        continue
                    mj = masks[idx2] & unc
                    if mi & ~mj == 0 and (mi != mj or pos2 < pos):
                        dominated = True
                        break
                if not dominated:
                    kept.append((g, idx))
            banned_prefix = banned
            counts_prefix = counts
            for ci, (g, idx) in enumerate(kept):
                if dfs(unc & ~masks[idx], k - 1, banned_prefix, counts_prefix):
                    return True
                if ci + 1 < len(kept):
                    banned_prefix |= 1 << idx
                    counts_prefix = counts_prefix[:]
                    for e in set_elems[idx]:
                        counts_prefix[e] -= 1
            return False

    for k in range(lb, ub):
        if dfs(full, k, 0, counts0[:]):
            return k
    return ub


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = [n for n in os.listdir(indir) if n.endswith(".in")][0]
    with open(os.path.join(indir, name), "rb") as f:
        nums = list(map(int, f.read().split()))
    out = []
    i = 1
    for _ in range(nums[0]):
        U = nums[i]
        M = nums[i + 1]
        i += 2
        masks = []
        for _ in range(M):
            k = nums[i]
            i += 1
            m = 0
            for j in range(i, i + k):
                m |= BIT[nums[j]]
            i += k
            masks.append(m)
        out.append(str(solve_one(U, masks)))
    with open(os.path.join(outdir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


main()
