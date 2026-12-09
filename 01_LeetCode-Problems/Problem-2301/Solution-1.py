class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        n, m = len(s), len(sub)

        mp = {}
        for a, b in mappings:
            if a not in mp:
                mp[a] = set()
            mp[a].add(b)

        pos = {}

        for i, ch in enumerate(s):
            pos[ch] = pos.get(ch, 0) | (1 << i)

        possible = (1 << (n - m + 1)) - 1

        for j, ch in enumerate(sub):
            matches = pos.get(ch, 0)

            if ch in mp:
                for nxt in mp[ch]:
                    matches |= pos.get(nxt, 0)

            possible &= (matches >> j)

            if possible == 0:
                return False

        return True