# Thinking

Example 1:

Input: `s = "ADOBECODEBANC", t = "ABC"`
Output: `"BANC"`
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string `t`.

## Naive solution

Have two indexes/pointers that both start at first character in `s`. `p1` will point to beginning of subwindow, `p2` to end.

`p2` moves forward until all characters from `t` are in subwindow. `p1` moves forward until it encounters a character in `t`. If this is the best subwindow we've found so far, save it.

Move `p1` forward by 1. Repeat process.

We have two dictionaries: `letters_needed` and `letters_found`. The former starts off with all the letters in `t` (and their counts). `letters_found` starts off empty, and as `p1` and `p2` move around, its contents change.

We also maintain a count of needed letters found, `needed_letters_count`. That count only increases when it's a letter that's actually needed. To illustrate, consider:

```
s = "SAASAAAADS"
t = "SAD"
```

We only need one "S" and one "A". Let's say that `p1` points to the first "S" and `p2` points to the "D". We'd have:

```
letters_needed = {"A": 0, "D": 0, "S": 0} 
letters_found = {"A": 6, "D": 1, "S": 2}
needed_letters_count = 3
```

If my thinking is right and the solution works, the solution is O(n + m), where n is the length of `s` and m the length of `t`.

### Tricky Details

My first solution didn't solve this one:

```
s = "bbaac"
t = "aba"
```

We should move p2 until the window covers all needed letters. Then we record `bbaa` as a candidate. Then we advance p1 to the next needed letter.

General steps:
* Move p2 until all needed letters are in window, or we reach end of string. If former, record candidate.
* Move p1 until we hit a needed letter. Record candidate, if any.

Moving either pointer means updating the `letters_found` dictionary.

## Second Iteration

I think my naive solution idea was basically right, but a little too awkward.

Consider:

```
s = "adobecodebancbbcaa"
t = "abc"
```

New idea: 

* Advance `p2` until we have a window with all needed letters or hit the end of `s`.
* If we have all needed letters, advance `p1` until we DON'T have all needed letters or move past `p2`
* Record the candidate, using `p1-1`
* Continue loop