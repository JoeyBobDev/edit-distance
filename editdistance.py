from collections import deque

class Overwrite:
    def __init__(self, index, char):
        self.index = index
        self.char = char
    def __repr__(self):
        return f"Overwrite({self.index}, '{self.char}')"
    def __eq__(self, other):
        return isinstance(other, Overwrite) and self.index == other.index and self.char == other.char

class Insert:
    def __init__(self, index, char):
        self.index = index
        self.char = char
    def __repr__(self):
        return f"Insert({self.index}, '{self.char}')"
    def __eq__(self, other):
        return isinstance(other, Insert) and self.index == other.index and self.char == other.char

class Delete:
    def __init__(self, index):
        self.index = index
    def __repr__(self):
        return f"Delete({self.index})"
    def __eq__(self, other):
        return isinstance(other, Delete) and self.index == other.index

class Edit:
    def __init__(self, operations):
        self.operations = operations
    def __len__(self):
        return len(self.operations)
    def __iter__(self):
        return iter(self.operations)
    def __repr__(self):
        return f"Edit({self.operations})"

def apply_edit(start, edit_ops):
    s = list(start)
    for op in edit_ops:
        if isinstance(op, Overwrite):
            s[op.index] = op.char
        elif isinstance(op, Insert):
            s.insert(op.index, op.char)
        elif isinstance(op, Delete):
            s.pop(op.index)
    return "".join(s)

def brute_force_edit(alphabet, start, end):
    queue = deque([Edit([])])
    while queue:
        candidate = queue.popleft()
        current_str = apply_edit(start, candidate.operations)
        if current_str == end:
            return candidate
        n = len(current_str)
        for i in range(n):
            for c in alphabet:
                if c != current_str[i]:
                    queue.append(Edit(candidate.operations + [Overwrite(i, c)]))
            queue.append(Edit(candidate.operations + [Delete(i)]))
        for i in range(n + 1):
            for c in alphabet:
                queue.append(Edit(candidate.operations + [Insert(i, c)]))
    return Edit([])

def dynamic_edit(s, t):
    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        dp[i][0] = i
    for j in range(1, n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s[i - 1] == t[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])

    # Backtrack from (m, n) to (0, 0), collecting ops in reverse order
    ops = []
    i, j = m, n
    while i > 0 or j > 0:
        if i > 0 and j > 0 and s[i - 1] == t[j - 1] and dp[i][j] == dp[i - 1][j - 1]:
            i -= 1
            j -= 1
        elif j > 0 and (i == 0 or dp[i][j] == dp[i][j - 1] + 1):
            # This insert will be applied at position j-1 in target prefix
            ops.append(("ins", j - 1, t[j - 1]))
            j -= 1
        elif i > 0 and (j == 0 or dp[i][j] == dp[i - 1][j] + 1):
            # Delete char at i-1 (in current prefix)
            ops.append(("del", i - 1, None))
            i -= 1
        else:
            # Overwrite s[i-1] with t[j-1]
            ops.append(("ovr", i - 1, t[j - 1]))
            i -= 1
            j -= 1

    # Reverse to get forward application order
    ops.reverse()

    # Now adjust indices so that they are valid when applied sequentially from start.
    # We simulate applying to a list and fix indices on the fly.
    final_ops = []
    sim = list(s)
    # We need to know current length at each step.
    # Instead of guessing, replay with adjusted indices:
    # Rebuild by walking through ops but track shifts.
    # Simpler: apply directly with index adjustments using a live list.
    # We'll recompute by simulating operations with correct indices:
    # Use a list of characters and adjust indices as we go.
    # Since we reversed ops, each op's index was relative to state *before* it in forward order?
    # Not exactly: backtracking ops store index relative to s[:i] at that step, which is the state *before*
    # applying that op in forward direction. So they should be valid if applied in forward order.
    # Let's just construct objects and rely on original indices.
    # However, delete indices may be out of range after prior deletes; fix by clamping.
    current = list(s)
    for kind, idx, ch in ops:
        if kind == "ins":
            # insert at position idx (if idx > len(current), clamp)
            pos = min(idx, len(current))
            final_ops.append(Insert(pos, ch))
            current.insert(pos, ch)
        elif kind == "del":
            # delete at position idx (clamp if needed)
            pos = min(idx, len(current) - 1) if current else 0
            if current:
                final_ops.append(Delete(pos))
                current.pop(pos)
        else:  # ovr
            pos = min(idx, len(current) - 1) if current else 0
            if current:
                final_ops.append(Overwrite(pos, ch))
                current[pos] = ch

    return Edit(final_ops)