# Exact Set Cover Benchmark (Python) entry for make.fun.
# Reads each <id>.in from MAKEFUN_INPUT_DIR (default /input) and writes the
# minimum number of subsets covering {0..U-1} (or -1) per instance, one per
# line, to <id>.out in MAKEFUN_OUTPUT_DIR (default /output).
import os


def prune_sets(sets, need):
    # Restrict to the uncovered elements, drop empty, duplicate and contained sets.
    uniq = {s & need for s in sets}
    uniq.discard(0)
    order = sorted(uniq, key=int.bit_count, reverse=True)
    kept = []
    for s in order:
        for k in kept:
            if s & ~k == 0:
                break
        else:
            kept.append(s)
    return kept


def reduce(sets, need):
    # Optimum-preserving reductions, repeated to a fixed point.
    # Returns (forced count, remaining sets, remaining need).
    forced = 0
    while True:
        sets = prune_sets(sets, need)
        if not need:
            return forced, sets, need
        cov = {}
        x = need
        while x:
            b = x & -x
            x ^= b
            cm = 0
            for i, s in enumerate(sets):
                if s & b:
                    cm |= 1 << i
            cov[b] = cm
        changed = False
        # An element in a single set forces that set.
        forced_sets = set()
        for cm in cov.values():
            if cm & (cm - 1) == 0:
                forced_sets.add(cm.bit_length() - 1)
        if forced_sets:
            for i in forced_sets:
                need &= ~sets[i]
            forced += len(forced_sets)
            continue
        # If every set holding e also holds f, covering e covers f: drop f.
        items = sorted(cov.items(), key=lambda kv: kv[1].bit_count())
        drop = 0
        for i in range(len(items)):
            be, ce = items[i]
            if drop & be:
                continue
            for j in range(i + 1, len(items)):
                bf, cf = items[j]
                if not (drop & bf) and ce & ~cf == 0:
                    drop |= bf
        if drop:
            need &= ~drop
            changed = True
        if not changed:
            return forced, sets, need


def search(sets, need):
    # Relabel the elements so that bit 0 is the element in the fewest sets:
    # the lowest uncovered bit is then the hardest element to cover.
    elems = []
    x = need
    while x:
        b = x & -x
        x ^= b
        d = 0
        w = 0
        for s in sets:
            if s & b:
                d += 1
                w |= s
        elems.append((w.bit_count(), d, b))
    elems.sort()
    n = len(elems)
    csets = []
    for s in sets:
        m = 0
        for i in range(n):
            if s & elems[i][2]:
                m |= 1 << i
        csets.append(m)
    csets.sort(key=int.bit_count, reverse=True)
    covd = {}
    nbd = {}
    for i in range(n):
        b = 1 << i
        cs = [s for s in csets if s & b]
        covd[b] = cs
        nb = 0
        for s in cs:
            nb |= s
        nbd[b] = nb
    full = (1 << n) - 1

    # Fixed dual weights: y[i] >= 0 with the weights of every set summing to
    # at most Q. Any cover of u then takes at least W(u) / Q sets, W(u) being
    # the weight of u, read from five byte tables. Start from 1/(largest set
    # holding i), then raise each weight by its sets' least spare capacity.
    Q = 1 << 24
    cap = [Q] * len(csets)
    holders = []
    y = [0] * n
    for i in range(n):
        b = 1 << i
        hs = [j for j in range(len(csets)) if csets[j] & b]
        holders.append(hs)
        y[i] = Q // max(csets[j].bit_count() for j in hs)
        for j in hs:
            cap[j] -= y[i]
    for i in range(n):
        d = min(cap[j] for j in holders[i])
        if d > 0:
            y[i] += d
            for j in holders[i]:
                cap[j] -= d
    tabs = []
    for base in range(0, 40, 8):
        tab = [0] * 256
        for v in range(1, 256):
            low = v & -v
            i = base + low.bit_length() - 1
            tab[v] = tab[v ^ low] + (y[i] if i < n else 0)
        tabs.append(tab)
    t0, t1, t2, t3, t4 = tabs
    lim = [r * Q for r in range(n + 2)]

    # Upper bound: greedy cover.
    u = full
    ub = 0
    while u:
        best = 0
        bc = -1
        for s in csets:
            c = (s & u).bit_count()
            if c > bc:
                bc = c
                best = s
        u &= ~best
        ub += 1

    # Lower bound: elements no two of which share a set each need their own set.
    c = full
    lb = 0
    while c:
        lb += 1
        c &= ~nbd[c & -c]
    w = t0[full & 255] + t1[full >> 8 & 255] + t2[full >> 16 & 255] + t3[full >> 24 & 255] + t4[full >> 32]
    lb = max(lb, -(-w // Q))
    if lb >= ub:
        return ub

    fail = {}
    fail_get = fail.get

    def dfs(u, r):
        # True when u (non-empty) can be covered by at most r sets, r >= 2.
        f = fail_get(u)
        if f is not None and f >= r:
            return False
        c = u
        cnt = 0
        while c:
            cnt += 1
            if cnt > r:
                fail[u] = r
                return False
            c &= ~nbd[c & -c]
        cs = covd[u & -u]
        if r == 2:
            for s in cs:
                v = u & ~s
                if not v:
                    return True
                for t in covd[v & -v]:
                    if v & ~t == 0:
                        return True
            fail[u] = 2
            return False
        r1 = r - 1
        L = lim[r1]
        kids = []
        for s in cs:
            v = u & ~s
            if not v:
                return True
            if t0[v & 255] + t1[v >> 8 & 255] + t2[v >> 16 & 255] + t3[v >> 24 & 255] + t4[v >> 32] > L:
                continue
            for w in kids:
                if w & ~v == 0:
                    break
            else:
                kids.append(v)
        if r1 == 2:
            for v in kids:
                for s in covd[v & -v]:
                    w = v & ~s
                    if not w:
                        return True
                    for t in covd[w & -w]:
                        if w & ~t == 0:
                            return True
        else:
            for v in kids:
                if dfs(v, r1):
                    return True
        fail[u] = r
        return False

    for r in range(lb, ub):
        if r == 1:
            for s in covd[1]:
                if full & ~s == 0:
                    return 1
            continue
        if dfs(full, r):
            return r
    return ub


def solve(u_size, sets):
    full = (1 << u_size) - 1
    union = 0
    for s in sets:
        union |= s
    if union != full:
        return -1
    forced, sets, need = reduce(sets, full)
    if not need:
        return forced
    return forced + search(sets, need)


def run(data):
    tokens = data.split()
    pos = 0
    t = int(tokens[pos])
    pos += 1
    out = []
    for _ in range(t):
        u_size = int(tokens[pos])
        m = int(tokens[pos + 1])
        pos += 2
        sets = []
        for _ in range(m):
            k = int(tokens[pos])
            pos += 1
            mask = 0
            for j in range(pos, pos + k):
                mask |= 1 << int(tokens[j])
            pos += k
            sets.append(mask)
        out.append(str(solve(u_size, sets)))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        result = run(data)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
            f.write(result)


main()
