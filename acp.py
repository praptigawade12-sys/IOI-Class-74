def is_sum_string(s):

    def check(a, b, remaining):
        total = str(int(a) + int(b))

        if not remaining.startswith(total):
            return False

        if remaining == total:
            return True

        return check(b, total, remaining[len(total):])

    n = len(s)

    for i in range(1, n):
        for j in range(i + 1, n):
            a = s[:i]
            b = s[i:j]

            if check(a, b, s[j:]):
                return True

    return False


s = input().strip()
print(is_sum_string(s))