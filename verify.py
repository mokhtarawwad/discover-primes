"""يعيد كل تجارب المقال ويكتب النتايج في results/results.md

    python verify.py          # لحد مليار (حوالي 30 ثانية)
    python verify.py 1e7      # أسرع، لحد 10 مليون

مش محتاج أي مكتبة خارجية.
"""
import sys
import time
from math import gcd, isqrt

from prime_wheel import count_columns, expected_count, primes_v2, shifted_columns, count_fast, count_upto, is_prime, last_primes, primes, primes_between, primes_upto, red_columns

LIMIT = int(float(sys.argv[1])) if len(sys.argv) > 1 else 1_000_000_000

# عدد الأوليات حتى 10^k كما هو منشور في الأدبيات (OEIS A006880)
KNOWN_PI = {10: 4, 100: 25, 1_000: 168, 10_000: 1_229, 100_000: 9_592, 1_000_000: 78_498,
            10_000_000: 664_579, 100_000_000: 5_761_455, 1_000_000_000: 50_847_534}
# القيم المنشورة (OEIS A006880)
BIG_PI = {10**10: 455_052_511, 10**11: 4_118_054_813, 10**12: 37_607_912_018}

out = []


def say(line=""):
    print(line)
    out.append(line)


def trial_division(n):
    """اختبار بسيط جداً ومستقل عن كل كود المشروع."""
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def main():
    t0 = time.time()
    say("# نتائج التحقق")
    say()
    say(f"أعيد توليدها بالأمر `python verify.py` حتى {LIMIT:,}.")
    say()

    # 1) كل رقم حتى مليون مقابل اختبار مستقل
    n1 = min(LIMIT, 1_000_000)
    ref = [n for n in range(n1 + 1) if trial_division(n)]
    ok_list = primes_upto(n1) == ref
    ok_gen = list(primes(n1)) == ref
    bad_is = sum(is_prime(n) != trial_division(n) for n in range(n1 + 1))
    say("## 1. كل رقم حتى مليون")
    say()
    say(f"- `primes_upto` مطابقة للقسمة التجريبية: **{'نعم' if ok_list else 'لا'}** ({len(ref):,} عدد أولي)")
    say(f"- المولّد `primes` مطابق: **{'نعم' if ok_gen else 'لا'}**")
    say(f"- `is_prime` على كل رقم من 0 إلى {n1:,}: **{bad_is}** خطأ")
    say()

    # 2) عدد الأوليات حتى 10^k مقابل القيم المنشورة
    say("## 2. عدد الأوليات مقابل القيم المنشورة")
    say()
    say("| حتى | عددنا | المنشور | تطابق | الوقت |")
    say("|---:|---:|---:|:-:|---:|")
    for x, known in KNOWN_PI.items():
        if x > LIMIT:
            break
        t = time.time()
        total, cols = count_upto(x)
        say(f"| {x:,} | {total:,} | {known:,} | {'✅' if total == known else '❌'} | {time.time() - t:.1f} ث |")
    say()

    # 2ب) أبعد من مليار: العد بدون سرد (Lucy Hedgehog) حتى تريليون، ومقارنته بالغربال عند مليار
    say("## 2ب. حتى تريليون: العد بدون سرد الأوليات")
    say()
    say(f"مطابقة الطريقتين عند مليار: الغربال {count_upto(10**9)[0]:,} والعد السريع {count_fast(10**9):,}")
    say()
    say("| حتى | العد السريع | المنشور | تطابق | الوقت | آخر أولي قبله |")
    say("|---:|---:|---:|:-:|---:|---:|")
    for x, known in BIG_PI.items():
        t = time.time()
        total = count_fast(x)
        last = primes_between(x - 1000, x - 1)[-1]
        say(f"| {x:,} | {total:,} | {known:,} | {'✅' if total == known else '❌'} | {time.time() - t:.1f} ث | {last:,} |")
    say()

    say("### الأعمدة الثمانية واحداً واحداً (count_columns)")
    say()
    say("| حتى | 1 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | المجموع + 3 = العد السريع؟ | أكبر فرق بين عمودين |")
    say("|---:|---:|---:|---:|---:|---:|---:|---:|---:|:-:|---:|")
    for e in (9, 10):
        c = count_columns(10**e)
        v = list(c.values())
        say(f"| 10^{e} | " + " | ".join(f"{x:,}" for x in v) + f" | {'✅' if sum(v) + 3 == count_fast(10**e) else '❌'} | {(max(v) - min(v)) / (sum(v) / 8) * 100:.4f}% |")
    say()

    # 2ج) القاعدة، الإصدار 2: أعمدة متحركة + عجلة أكبر، مقابل الغربال المقطعي
    say("## 2ج. القاعدة، الإصدار 2")
    say()
    say(f"الأعمدة المتحركة بعد 10^k مع لفة 30: {shifted_columns(10**12, 30)} (نفسها لكل k)")
    say()
    say("| البداية | العرض | العجلة | الأوليات | مطابق للغربال | نسبة المختبَر | المتوقع من القانون |")
    say("|---:|---:|---:|---:|:-:|---:|---:|")
    for st, w in ((10**12, 100_000), (2_500_000, 10_000), (1, 10_000)):
        truth = primes_between(st, st + w - 1)
        for m in (30, 210, 2310):
            got, tested = primes_v2(st, w, m)
            say(f"| {st:,} | {w:,} | {m} | {len(got):,} | {'✅' if got == truth else '❌'} | {tested / w * 100:.1f}% | {expected_count(max(st, 2), w):,.0f} |")
    say()

    # 3) الأعمدة الحمرا الثمانية حتى الحد
    total, cols = count_upto(LIMIT)
    say(f"## 3. الأعمدة الثمانية في لفة 30 حتى {LIMIT:,}")
    say()
    say("| العمود | عدد الأوليات |")
    say("|---:|---:|")
    for r in sorted(cols, key=lambda r: r or 30):
        say(f"| {r or 30} | {cols[r]:,} |")
    spread = max(cols.values()) - min(cols.values())
    say()
    say(f"المجموع مع 2 و3 و5: **{total:,}**. الفرق بين أكبر وأصغر عمود: {spread:,} "
        f"({spread / (sum(cols.values()) / 8) * 100:.3f}%).")
    say()

    # 4) آخر الأوليات قبل الحد
    tail = last_primes(10, LIMIT)
    ok_tail = all(trial_division(p) for p in tail)
    say(f"## 4. آخر 10 أوليات قبل {LIMIT:,}")
    say()
    say(", ".join(f"{p:,}" for p in tail) + f" — كلها أولية بالقسمة التجريبية: **{'نعم' if ok_tail else 'لا'}**")
    say()

    # 5) قانون الأعمدة لكل لفة من 1 إلى 1000
    P = primes_upto(min(LIMIT, 1_000_000))
    rule_ok = 0
    for m in range(1, 1001):
        c = [0] * (m + 1)
        for p in P:
            c[(p - 1) % m + 1] += 1
        red = sum(1 for k in range(1, m + 1) if c[k] > 1)
        one = sum(1 for k in range(1, m + 1) if c[k] == 1)
        empty = m - red - one
        phi = len(red_columns(m))
        omega = sum(1 for p in P if p <= m and m % p == 0)
        rule_ok += (red, one, empty) == (phi, omega, m - phi - omega)
    say("## 5. قانون الأعمدة لكل لفة من 1 إلى 1000 (الأوليات حتى مليون)")
    say()
    say(f"أعمدة حمراء = φ(m)، صفراء = عدد قواسم m الأولية، والباقي فارغ: صحيح في **{rule_ok} من 1000** لفة.")
    say()
    say(f"_الوقت الكلي: {time.time() - t0:.0f} ثانية._")

    with open("results/results.md", "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
