class Solution:

  def minWindow(self, s: str, t: str) -> str:
    if len(t) > len(s):
      return ""

    data = defaultdict(int)
    check = defaultdict(int)
    for ch in t:
      data[ch] += 1

    have = 0
    need = len(data)
    best_len = float("inf")  # <-- Храним лучшую длину отдельно!
    lbest = rbest = 0
    l = 0

    for r in range(len(s)):
      ch = s[r]
      if ch in data:
        check[ch] += 1
        if check[ch] == data[ch]:
          have += 1

      while have == need:
        if (r - l + 1) < best_len:  # <-- Теперь сравниваем число с числом, никакого nan
          best_len = r - l + 1
          lbest, rbest = l, r

        left_ch = s[l]
        if left_ch in data:
          check[left_ch] -= 1
          if check[left_ch] < data[left_ch]:
            have -= 1
        l += 1

    if best_len == float("inf"):
      return ""

    return s[lbest : rbest + 1]

