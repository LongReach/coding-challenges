from typing import List, Dict, Tuple, Optional

class Solution:

    debug = False

    def __init__(self):
        self.letters_needed: Dict[str, int] = {}
        self.letters_found: Dict[str, int] = {}
        self.tally: int = 0
        self.desired_tally: int = 0

    def print(self, my_string: str):
        if self.debug:
            print(my_string)

    def is_needed(self, c: str) -> bool:
        return self.letters_needed.get(c, 0) > 0

    def handle_letter(self, c: str, add: bool = True):
        if add:
            found_count = self.letters_found.get(c, 0)
            needed_count = self.letters_needed[c]
            if found_count < needed_count:
                self.tally += 1

            self.letters_found[c] = found_count + 1
        else:
            found_count = self.letters_found.get(c, 0)
            needed_count = self.letters_needed[c]
            if found_count <= needed_count:
                self.tally -= 1

            self.letters_found[c] = found_count - 1

    def minWindow(self, s: str, t: str) -> str:
        # Easy outs
        if len(s) == 0 or len(t) == 0:
            return ""

        # Build reference dictionary
        for c in t:
            self.letters_needed[c] = 1 if self.letters_needed.get(c) is None else self.letters_needed[c] + 1
            self.desired_tally += 1

        self.print(f"Running search for s = '{s}', t = '{t}'")
        self.print(f"Reference dict is: {self.letters_needed}")

        best_substring = None

        # These define the range of the substring. p2 points to the last letter.
        p1 = 0
        p2 = -1

        while p1 < len(s):

            # Advance p2 until we have a window with all needed letters or hit the end of s.
            while p2 < len(s) - 1:
                p2 += 1
                if self.is_needed(s[p2]):
                    self.handle_letter(s[p2], add=True)
                    if self.tally == self.desired_tally:
                        break

            if self.tally != self.desired_tally:
                # p2 has gotten to the end without a workable substring being found (for this position of p1)
                self.print("p2 reaches end")
                break

            # Since we have all needed letters, advance p1 until we DON'T have all needed letters or move past p2

            while p1 <= p2:
                if self.is_needed(s[p1]):
                    self.handle_letter(s[p1], add=False)
                p1 += 1
                if self.tally != self.desired_tally:
                    break

            candidate = s[p1-1:p2+1]
            self.print(f"Got candidate after p1 move: {candidate}")
            if best_substring is None or len(candidate) < len(best_substring):
                best_substring = candidate

        if best_substring is None:
            best_substring = ""

        self.print(f"Final result: {best_substring}")
        return best_substring


tests = []
s = "ADOBECODEBANC"
t = "ABC"
tests.append((s, t, "BANC", -1))
s = "SAASAAAADS"
t = "SAD"
tests.append((s, t, "ADS", -2))
s = "a"
t = "a"
tests.append((s, t, "a", -3))
s = "a"
t = "aa"
tests.append((s, t, "", -4))
s = "a"
t = "b"
tests.append((s, t, "", 112))
s = "bbaac"
t = "aba"
tests.append((s, t, "baa", 182))
s = "adobecodebancbbcaa"
t = "abc"
tests.append((s, t, "bca", 197))

Solution.debug = False
for _s, _t, desired_result, test_num in tests:
    print(f"Running test {test_num}")
    result = Solution().minWindow(_s, _t)
    if result == desired_result:
        print(f"Got right result for test {test_num}")
    else:
        print(f"Got wrong result for test {test_num}: was '{result}', should be '{desired_result}'")
        print("\nRunning again:")
        Solution.debug = True
        result = Solution().minWindow(_s, _t)
        break
