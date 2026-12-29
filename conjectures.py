"""نختبر 4 حدسيات مفتوحة على الأعداد لحد مليون، ونشوف أنهي عمود أحمر فيه أوليات أكتر.

الاختبار لحد مليون بيقول: «لقينا مثال يكسرها؟» ولا لأ.
لكنه مايثبتش ولا ينفي إنها صح للأبد.
"""
from math import gcd, isqrt
from prime_wheel import primes_upto, red_columns

LIMIT = 1_000_000
P = primes_upto(LIMIT)
IS = bytearray(LIMIT + 1)
for p in P:
    IS[p] = 1


def miller_rabin(n):
    """اختبار أولية مضبوط لأي رقم أقل من 3.3 × 10^24."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def goldbach():
    """كل زوجي من 4 لمليون = أولي + أولي؟"""
    worst, worst_n, fail = 0, 4, []
    for n in range(4, LIMIT + 1, 2):
        for p in P:
            if IS[n - p]:
                if p > worst:
                    worst, worst_n = p, n
                break
        else:
            fail.append(n)
    print(f"1) جولدباخ: جرّبنا {LIMIT // 2 - 1:,} عدد زوجي. اللي فشل: {len(fail)}.")
    print(f"   أصعب واحد {worst_n:,} = {worst} + {worst_n - worst:,} (أصغر أولي احتاجه {worst}).")


def legendre():
    """فيه أولي بين n² و (n+1)² ؟"""
    counts = []
    n = 1
    while (n + 1) ** 2 <= LIMIT:
        c = sum(IS[n * n + 1:(n + 1) ** 2])
        counts.append((c, n))
        n += 1
    low = min(counts)
    fail = [n for c, n in counts if c == 0]
    print(f"2) ليجاندر: جرّبنا n من 1 لـ {n - 1} (لحد مليون). اللي فشل: {len(fail)}.")
    print(f"   أقل عدد أوليات في فترة: {low[0]} (بين {low[1]}² و {low[1] + 1}²). وآخر فترة فيها {counts[-1][0]}.")


def n2_plus_1():
    """أوليات على الشكل n² + 1"""
    under = [n for n in range(1, isqrt(LIMIT - 1) + 1) if IS[n * n + 1]]
    print(f"3) n²+1: لحد مليون فيه {len(under)} أولي، أولهم {[n * n + 1 for n in under[:8]]}")
    c, mark = 0, 10
    print("   ولو n نفسها لحد مليون (الأرقام لحد 10^12):")
    for n in range(1, LIMIT + 1):
        c += miller_rabin(n * n + 1)
        if n == mark:
            print(f"   n لحد {n:>9,}: {c:>7,} أولي ({c / n * 100:.1f}%)")
            mark *= 10
    print("   العدد بيزيد على طول ومش بيقف، بس ده مش إثبات.")


def lucas_lehmer(p):
    """اختبار لوكاس-ليمر: هل 2^p − 1 أولي؟ (p أولي فردي)"""
    m, s = (1 << p) - 1, 4
    for _ in range(p - 2):
        s = (s * s - 2) % m
    return s == 0


def mersenne(top=5000):
    under = [(p, 2 ** p - 1) for p in P if 2 ** p - 1 <= LIMIT]
    found = [p for p in P if p <= top and (p == 2 or lucas_lehmer(p))]
    print(f"4) ميرسين: لحد مليون فيه {sum(IS[m] for _, m in under)} بس: {[m for p, m in under if IS[m]]}")
    print(f"   وبلوكاس-ليمر لكل p أولي لحد {top}: لقينا {len(found)}: {found}")
    print(f"   وأكبرهم 2^{found[-1]}−1 فيه {len(str(2 ** found[-1] - 1)):,} رقم. المعروف كله 52، وآخرهم 2^136279841−1.")


def chebyshev_race():
    """في كل لفة: أنهي عمود أحمر فيه أوليات أكتر لحد مليون؟"""
    print("\nأنهي عمود فيه أوليات أكتر؟")
    for m in (3, 4, 6, 10, 12, 30):
        cols = red_columns(m)
        cnt = {r: 0 for r in cols}
        for p in P:
            r = (p - 1) % m + 1
            if r in cnt:
                cnt[r] += 1
        top = max(cnt, key=cnt.get)
        squares = {(x * x) % m or m for x in range(1, m + 1) if gcd(x, m) == 1}
        tag = "مش مربع" if top not in squares else "مربع"
        print(f"   لفة {m:>2}: " + "، ".join(f"{r}:{c:,}" for r, c in cnt.items())
              + f"  ← الأكبر {top} ({tag}). الفرق بين الأكبر والأصغر {max(cnt.values()) - min(cnt.values())}")
    lead, total = 0, 0
    for m in range(3, 1001):
        cols = red_columns(m)
        squares = {(x * x) % m or m for x in cols}
        if len(squares) == len(cols):
            continue
        cnt = {r: 0 for r in cols}
        for p in P:
            r = (p - 1) % m + 1
            if r in cnt:
                cnt[r] += 1
        sq = sum(cnt[r] for r in squares) / len(squares)
        non = sum(c for r, c in cnt.items() if r not in squares) / (len(cols) - len(squares))
        total += 1
        lead += non > sq
    print(f"   من {total} لفة (3 لـ 1000): الأعمدة اللي «مش مربعات» كسبت في {lead} لفة ({lead / total * 100:.0f}%).")


if __name__ == "__main__":
    goldbach()
    legendre()
    n2_plus_1()
    mersenne()
    chebyshev_race()
