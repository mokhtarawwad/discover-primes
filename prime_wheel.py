"""مولّد أعداد أولية مبني على نمط أعمدة الأسطوانة.

الفكرة: لو رصّينا الأعداد في لفات طولها m، فالأعمدة اللي رقمها
بيشارك m في قاسم كلها فاضية من الأوليات (إلا الأوليات اللي بتقسم m نفسها).
فبنجرّب الأعمدة الحمرا بس، وبنتخطى الباقي من غير اختبار.
"""
from functools import lru_cache
from math import gcd, isqrt


@lru_cache(maxsize=64)
def red_columns(m):
    """أرقام الأعمدة الحمرا: من 1 لـ m، واللي مالهاش قاسم مشترك مع m."""
    return tuple(r for r in range(1, m + 1) if gcd(r, m) == 1)


@lru_cache(maxsize=64)
def small_primes(m):
    """الأوليات اللي بتقسم m (الأعمدة الصفرا)."""
    out, n, p = [], m, 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return tuple(out)


def primes(limit=None, m=210):
    """يولّد الأعداد الأولية بالترتيب.

    limit: آخر رقم (None = من غير نهاية).
    m: أرقام اللفة. الأحسن 30 أو 210 أو 2310.
    """
    base = small_primes(m)              # الأعمدة الصفرا: فيها 2 و3 و5 و7 نفسهم بس
    wait = list(base)                   # بنطلّعهم في مكانهم بالترتيب
    cols = red_columns(m)
    found = []                          # أوليات نختبر بيها، أكبر من base
    turn = 0
    while True:
        for r in cols:                  # الأعمدة الحمرا بس
            n = turn * m + r
            if n == 1:
                continue
            if limit is not None and n > limit:
                yield from (p for p in wait if p <= limit)
                return
            while wait and wait[0] < n:
                yield wait.pop(0)
            # القسمة على 2 و3 و5 و7 مش محتاجينها: العمود الأحمر مضمون مايقبلهاش.
            # بنقسم على الأوليات اللي لقيناها لحد الجذر التربيعي بس.
            root, is_prime = isqrt(n), True
            for p in found:
                if p > root:
                    break
                if n % p == 0:
                    is_prime = False
                    break
            if is_prime:
                found.append(n)
                yield n
        turn += 1


def is_prime(n, m=210):
    """هل n أولي؟ نفس الفكرة: العمود الأول، وبعدين القسمة على الأعمدة الحمرا بس."""
    if n < 2:
        return False
    base = small_primes(m)
    for p in base:                      # لو n في عمود فاضي أو أصفر
        if n % p == 0:
            return n == p
    cols = red_columns(m)
    root = isqrt(n)
    turn = 0
    while True:
        for r in cols:                  # قواسم محتملة من الأعمدة الحمرا بس
            d = turn * m + r
            if d == 1:
                continue
            if d > root:
                return True
            if n % d == 0:
                return False
        turn += 1


def primes_upto(limit, m=30):
    """كل الأوليات لحد limit بسرعة (20 مليون في ثواني).

    نفس الاكتشاف: كل أولي بعد الأعمدة الصفرا هو  p = m·k + r  و r عمود أحمر.
    بنشطب مضاعفات كل أولي (غربال)، وبعدين بنقرا الأعمدة الحمرا بس.
    """
    if limit < 2:
        return []
    flag = bytearray([1]) * (limit + 1)
    flag[0] = flag[1] = 0
    for p in range(2, isqrt(limit) + 1):
        if flag[p]:
            flag[p * p::p] = bytes(len(range(p * p, limit + 1, p)))
    out = [p for p in small_primes(m) if p <= limit]
    cols = red_columns(m)
    for k in range(limit // m + 1):     # p = m·k + r
        start = k * m
        for r in cols:
            n = start + r
            if n > limit:
                break
            if flag[n]:
                out.append(n)
    out.sort()                          # الأعمدة الصفرا ممكن تيجي في النص لو m مش أولي صغير
    return out


def count_upto(limit, m=30, size=10_000_000):
    """يعدّ الأوليات لحد limit (مليار وأكتر) جزء جزء، ويرجّع عدد كل عمود أحمر.

    نفس المعادلة p = m·k + r: في كل جزء بنشطب المضاعفات،
    وبعدين بنعدّ الأعمدة الحمرا بس.
    """
    base = primes_upto(isqrt(limit))
    yellow = [p for p in small_primes(m) if p <= limit]
    cols = red_columns(m)
    count = {r % m: 0 for r in cols}
    lo = 0
    while lo <= limit:
        hi = min(lo + size, limit + 1)                  # الجزء [lo, hi)
        flag = bytearray([1]) * (hi - lo)
        for p in base:
            if p * p >= hi:
                break
            start = max(p * p, (lo + p - 1) // p * p)
            flag[start - lo::p] = bytes(len(range(start, hi, p)))
        for i in range(lo, min(hi, 2)):
            flag[i - lo] = 0                            # 0 و 1 مش أوليات
        for r in count:                                 # الأعمدة الحمرا بس
            first_n = lo + (r - lo) % m
            count[r] += flag[first_n - lo::m].count(1)
        lo = hi
    total = len(yellow) + sum(count.values())
    return total, count


def primes_between(lo, hi, m=30):
    """الأوليات من lo لحد hi (بما فيهم)، من غير ما نبدأ من الصفر.

    بنشطب مضاعفات الأوليات الصغيرة (لحد جذر hi) جوه المدى بس،
    وبعدين بناخد الأعمدة الحمرا p = m·k + r.
    """
    lo = max(lo, 0)
    if hi < lo:
        return []
    flag = bytearray([1]) * (hi - lo + 1)
    for p in primes_upto(isqrt(hi)):
        start = max(p * p, (lo + p - 1) // p * p)
        flag[start - lo::p] = bytes(len(range(start, hi + 1, p)))
    out = [p for p in small_primes(m) if lo <= p <= hi]
    cols = set(red_columns(m))
    for n in range(max(lo, 2), hi + 1):
        if flag[n - lo] and ((n - 1) % m + 1) in cols:
            out.append(n)
    return sorted(out)


def last_primes(count, below):
    """آخر count عدد أولي قبل below."""
    width = 2 * count * max(10, len(str(below)) * 3)    # مدى كفاية، ونوسّعه لو لزم
    while True:
        got = primes_between(max(0, below - width), below - 1)
        if len(got) >= count or width >= below:
            return got[-count:]
        width *= 2


def first(k, m=210):
    """أول k عدد أولي."""
    out = []
    for p in primes(m=m):
        out.append(p)
        if len(out) == k:
            return out


if __name__ == "__main__":
    print("أول 30 عدد أولي:", first(30))
    import time
    t = time.time()
    big = primes_upto(20_000_000)
    print(f"الأوليات لحد 20 مليون: {len(big):,} عدد، آخرهم {big[-1]:,} ({time.time() - t:.1f} ثانية)")
    for m in (6, 30, 210, 2310):
        c = len(red_columns(m))
        print(f"لفة {m}: نجرّب {c} عمود من {m} = نتخطى {100 - c * 100 / m:.0f}% من الأرقام")

def count_fast(n):
    """عدد الأوليات حتى n بدون سردها (خوارزمية Lucy Hedgehog، حوالي n^(3/4) خطوة).
    تصلح حتى تريليون وأكثر. تُرجع العدد فقط."""
    import numpy as np
    from math import isqrt
    if n < 2:
        return 0
    r = isqrt(n)
    idx = np.arange(r + 1, dtype=np.int64)
    sm = idx - 1                                  # sm[v] = عدد الأوليات <= v  (v <= r)
    lg = np.zeros(r + 1, dtype=np.int64)          # lg[i] = عدد الأوليات <= n // i
    lg[1:] = n // idx[1:] - 1
    for p in range(2, r + 1):
        if sm[p] == sm[p - 1]:
            continue
        sp, p2 = sm[p - 1], p * p
        lim = min(r, n // p2)
        i = idx[1:lim + 1]
        d = i * p
        small = d <= r
        sub = np.empty(lim, dtype=np.int64)
        sub[small] = lg[d[small]]
        sub[~small] = sm[n // d[~small]]
        lg[1:lim + 1] -= sub - sp
        if p2 <= r:
            v = idx[p2:]
            sm[p2:] -= sm[v // p] - sp
    return int(lg[1])


def count_columns(n):
    """عدد الأوليات الأكبر من 5 حتى n في كل عمود 30k + r بدون سردها.
    نفس طريقة Lucy، لكن بجدول لكل عمود: عند حذف مضاعفات p، العمود c يأخذ من العمود c × p⁻¹ (mod 30).
    تريليون يأخذ حوالي 20 دقيقة. تُرجع قاموساً {r: العدد}."""
    import numpy as np
    from math import isqrt
    R=[1,7,11,13,17,19,23,29]; RI={r:i for i,r in enumerate(R)}
    r=isqrt(n); idx=np.arange(r+1,dtype=np.int64)
    def cnt(v,c):  # integers 2..v with v ≡ c (mod 30)
        k=(v-c)//30+1; k=np.where(v>=c,k,0)
        return k-(1 if c==1 else 0)
    sm=np.stack([cnt(idx,c) for c in R]); sm=np.maximum(sm,0)
    q=np.zeros(r+1,dtype=np.int64); q[1:]=n//idx[1:]
    lg=np.stack([cnt(q,c) for c in R]); lg[:,0]=0; lg=np.maximum(lg,0)
    for p in range(7,r+1):
        cp=RI.get(p%30)
        if cp is None or sm[cp,p]==sm[cp,p-1]: continue
        inv=pow(p,-1,30); src=[RI[(c*inv)%30] for c in R]
        sp=sm[src,p-1][:,None]; p2=p*p; lim=min(r,n//p2)
        i=idx[1:lim+1]; d=i*p; small=d<=r
        sub=np.empty((8,lim),dtype=np.int64)
        sub[:,small]=lg[src][:,d[small]]
        sub[:,~small]=sm[src][:,n//d[~small]]
        lg[:,1:lim+1]-=sub-sp
        if p2<=r:
            v=idx[p2:]; sm[:,p2:]-=sm[src][:,v//p]-sp
    return {c:int(lg[i,1]) for i,c in enumerate(R)}


# ---------- القاعدة، الإصدار 2 ----------

def is_prime_mr(n):
    """اختبار ميلر–رابين حتمي لكل n < 3.3 × 10^24 (بأول 13 عدد أولي كأساسات)."""
    if n < 2:
        return False
    B = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for p in B:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in B:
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


def shifted_columns(start, m=210):
    """الأعمدة المتحركة: المسافات d اللي ممكن start + d يكون عندها أولي.

    d ≡ r − start (mod m) لكل عمود أحمر r. مثلاً بعد 10^k مع m = 30:
    1، 3، 7، 9، 13، 19، 21، 27.
    """
    return sorted({(r - start) % m for r in red_columns(m)})


def primes_v2(start, width, m=210, limit=None):
    """الإصدار 2: الأوليات في [start, start + width) بالأعمدة المتحركة واختبار ميلر–رابين.

    يبدأ من أي عدد مباشرة، ويختبر φ(m)/m فقط من الأعداد
    (26.7% مع 30، و22.9% مع 210، و20.8% مع 2310). يرجع (القائمة، عدد المختبَر).
    """
    end = start + width
    out = [p for p in small_primes(m) if start <= p < end]
    D = shifted_columns(start, m)
    tested = 0
    for base in range(start, end, m):
        for d in D:
            n = base + d
            if n >= end:
                break
            if n < 2:
                continue
            tested += 1
            if is_prime_mr(n):
                out.append(n)
                if limit and len(out) >= limit:
                    return sorted(out), tested
    return sorted(out), tested


def expected_count(start, width):
    """قانون الأعداد الأولية: حوالي width / ln N عدد أولي قرب N."""
    from math import log
    return width / log(start + width / 2)
