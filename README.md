**[النسخة العربية](README.ar.md)** · **[▶ Open the interactive journey](https://mokhtarawwad.github.io/discover-primes/)** · **[🎮 Kids edition: the Prime Number Adventure](https://mokhtarawwad.github.io/discover-primes/kids.html)**

# Discover the primes yourself

**A journey from a picture of a spiral to a formula that produces every prime up to one billion, with interactive tools and code you can run yourself.**

This is an educational article. It presents nothing new to mathematics: everything we reach has been known for a long time, and the end of the article names who found it and when. What it shows is how you can get there on your own, by drawing, experimenting and asking why, and then check it by computation.

<p align="center"><img src="docs/img/spiral.png" width="46%" alt="Prime spiral"> <img src="docs/img/cylinder.png" width="46%" alt="Cylinder with 30 numbers per turn"></p>

**Try the tools:** [the bilingual interactive journey](docs/index.html) · [spiral, cone and cylinder](docs/spiral.html) · [step-by-step prime lesson (Arabic)](docs/lesson.html)

> Live pages: **https://mokhtarawwad.github.io/discover-primes/** · [spiral](https://mokhtarawwad.github.io/discover-primes/spiral.html) · [lesson](https://mokhtarawwad.github.io/discover-primes/lesson.html)

> 📄 **Scientific report:** the same work written as a paper (abstract, method, results, verification, limitations), with a plain-language note under each section: [REPORT.md](REPORT.md) · [interactive version](https://mokhtarawwad.github.io/discover-primes/paper.html)

> 🔭 **Prime atlas:** the five pictures mathematicians use to see primes (factorization diagrams, polar spirals, the Ulam spiral, gaps, and Riemann's waves), each interactive with a step-by-step "why": [atlas.html](https://mokhtarawwad.github.io/discover-primes/atlas.html)

## What this article explains, proves and gives you

| | |
|---|---|
| **Explains** | What primes are, how a sieve catches them, why they line up on a spiral and in columns on a cylinder, and the biggest open questions |
| **Proves** | Every prime after 5 is 30k + r with r in 8 columns (and why); full columns number φ(m), checked for m = 1…1000; the formula reproduces the published count to one billion: 50,847,534 |
| **Doesn't prove** | Goldbach, twin primes, Legendre, n² + 1, Mersenne stay open: no counterexample is not a proof |
| **Gives you** | The scientist's habit (draw, notice, ask why, experiment, verify), the idea behind online security, a ready bilingual teaching tool |

**Primes in daily life:** the browser padlock and RSA (factoring is hard), digital signatures on updates, gear tooth counts with no common factor so wear spreads evenly, hash tables and random number generators, and cicadas that emerge every 13 or 17 years.

**The journey in four stops:**

| Stop | Level | Chapters |
|---|---|---|
| 1. The start | Easy | What a prime is; the sieve |
| 2. Patterns | Medium | The spiral; the cylinder and its empty columns |
| 3. The formula | Deeper | p = 30k + r; verification to a billion; Chebyshev's race |
| 4. The frontier | The edge | Conjectures; the magic formula; why primes matter; what's new; what's unsolved |

---

## 1. What is a prime?

A prime is a number above 1 that is divisible only by 1 and itself: 2, 3, 5, 7, 11, 13, ...

A number with other divisors is **composite**, like 12 = 2 × 2 × 3. Every number above 1 is either prime or a product of primes in exactly one way (the fundamental theorem of arithmetic), which is why primes are called the atoms of arithmetic.

**Quick test:** to check whether n is prime, try dividing by primes up to √n. If n = a × b, one of the two must be ≤ √n.

## 2. The spiral: primes are not quite random

Place n at distance √n from the centre, at angle 2π√n. This is the **Sacks spiral** (Robert Sacks, 1994), a round version of the **Ulam spiral** (Stanisław Ulam, 1963). Colour the primes red and something odd appears: they gather along **curves**.

<p align="center"><img src="docs/img/spiral-zoom.png" width="70%" alt="The spiral, zoomed in"></p>

## 3. Curves and Euler's polynomial

Each turn of the Sacks spiral starts at a square (1, 4, 9, 16, ...), so numbers of the form **k² + c** sit on one curve and **k² + k + c** on another. Some curves are very rich in primes. The most famous is **Euler's** (1772):

$$f(k) = k^2 + k + 41$$

It is prime for every k from 0 to 39, forty primes in a row, and fails at k = 40 because 40² + 40 + 41 = 41². Up to one million it gives **581 primes out of 1000 values** (58%), while about 7% of ordinary numbers in that range are prime.

## 4. From spiral to cylinder: empty columns

Make every turn the same length m. Each **vertical column** then holds numbers with the same remainder mod m.

<p align="center"><img src="docs/img/cylinder-14.png" width="70%" alt="Primes per column with 14 per turn"></p>

**Example: 14 per turn** (numbers up to 1,680):

| Column type | How many | Columns |
|---|---:|---|
| 🔴 many primes | 6 | 1, 3, 5, 9, 11, 13 |
| 🟡 exactly one prime | 2 | 2 and 7 |
| ⚪ empty | 6 | 4, 6, 8, 10, 12, 14 |

**Why are the empty columns empty?** Because 14 = 2 × 7. Column 4 holds 4, 18, 32, 46, ... all even. Any column whose number shares a factor with 14 is entirely divisible by that factor, so it can hold no prime. Column 2 holds 2 itself and then only even numbers, so exactly one prime.

## 5. The three-column law

| Column | How many | Meaning |
|---|---|---|
| 🔴 red | **φ(m)** | numbers from 1 to m sharing no factor with m (Euler's totient, 1763) |
| 🟡 yellow | **ω(m)** | primes that divide m |
| ⚪ empty | **m − φ(m) − ω(m)** | the rest |

**Example: 42 per turn.** 42 = 2 × 3 × 7. Removing multiples of 2 leaves 21 columns, of 3 leaves 14, of 7 leaves **12** = φ(42). So 12 red, 3 yellow, and **27 empty** (64%). Its neighbours 41 and 43 have no empty column at all, because they are prime.

> We checked this law on **every m from 1 to 1000** using the primes up to one million: true in 1000 of 1000.

## 6. Comparing every turn length from 1 to 1000

<p align="center"><img src="docs/img/compare.png" width="80%" alt="Share of empty columns for each m"></p>

| Observation | Reason |
|---|---|
| **No empty column** for 169 values | 1 and the 168 primes below 1000 |
| Emptiest: **840** (76.7%) | 840 = 2³ × 3 × 5 × 7 has many small prime factors |
| Record holders: 6, 30, 210, 840 | products of the first primes |
| First values of the empty count | 0, 0, 0, 1, 0, 2, 0, 3, 2, 4, 0, 6, ... |

What decides the number of empty columns is not the size of m, but **the small primes that divide it**.

## 7. The formula: p = 30k + r

With 30 = 2 × 3 × 5 per turn, only 8 of 30 columns are red:

$$r \in \{1,\ 7,\ 11,\ 13,\ 17,\ 19,\ 23,\ 29\}$$

So **every prime above 5** has the form

$$\boxed{p = 30k + r}, \quad k = 0, 1, 2, \dots$$

Not everything the formula produces is prime: k = 1, r = 19 gives 49 = 7 × 7. So we add a condition:

$$p \text{ is prime} \iff p \bmod q \neq 0 \text{ for every prime } 7 \le q \le \sqrt{p}$$

Division by 2, 3 and 5 is never needed. The primes are {2, 3, 5} together with the values that pass the condition.

| Numbers per turn | Red columns | Skipped |
|---:|---:|---:|
| 6 | 2 | 67% |
| 30 | 8 | 73% |
| 210 | 48 | 77% |
| 2310 | 480 | 79% |

This is known as **wheel factorisation**, a refinement of the sieve of Eratosthenes.

```python
from prime_wheel import primes_upto, count_upto, last_primes, is_prime

primes_upto(1000)                  # every prime up to 1000
is_prime(999_999_937)              # True
count_upto(1_000_000_000)          # how many up to a billion, per column
last_primes(10, 1_000_000_000)     # the last 10 primes below a billion
```

### 7b. The rule, version 2

Testing the primes after $10^k$ (12,848 primes, $10^6$ to $10^{24}$) gave three facts, and each one improves the rule:

| Fact | What it adds to the rule |
|---|---|
| $10^k$ leaves remainder 10 on division by 30, so the distances $d$ to the primes after it fall in 8 classes only: 1, 3, 7, 9, 13, 19, 21, 27 | **Shifted columns:** from any start $N$, test only $N + d$ with $d \equiv r - N \pmod m$. No need to start from zero |
| Adding 7 and 11 to 2, 3, 5 removes more columns | **A bigger wheel:** test 26.7% of numbers with 30, 22.9% with 210, 20.8% with 2310 |
| Near $N$ about 1 number in $\ln N$ is prime | **An estimate:** expect about $w / \ln N$ primes in $w$ numbers |

$$p = N + d,\quad d \equiv r - N \pmod m,\quad \gcd(r, m) = 1,\quad \text{then test } p$$

The rule still gives **every** prime exactly, because every number in the red columns is tested. It cannot skip the test: each bigger wheel saves less than the one before, and which distance is prime next still looks random (the distances themselves are prime about as often as any small numbers, 20% against 21%).

```python
from prime_wheel import shifted_columns, primes_v2, expected_count

shifted_columns(10**12, 30)             # [1, 3, 7, 9, 13, 19, 21, 27]
primes_v2(10**12, 100_000, m=2310)      # (3,614 primes, 20,800 numbers tested)
expected_count(10**12, 100_000)         # about 3,619
```

Checked in `verify.py` against the segmented sieve: identical lists for all three wheels after $10^{12}$, after 2,500,000 and from 1. The article's range tool uses the same rule.

## 8. Verification to one billion

| Up to | Our count | Published | Match |
|---:|---:|---:|:-:|
| 1,000 | 168 | 168 | ✅ |
| 1,000,000 | 78,498 | 78,498 | ✅ |
| 10,000,000 | 664,579 | 664,579 | ✅ |
| 100,000,000 | 5,761,455 | 5,761,455 | ✅ |
| 1,000,000,000 | **50,847,534** | **50,847,534** | ✅ |
| 10,000,000,000 | 455,052,511 | 455,052,511 | ✅ |
| 100,000,000,000 | 4,118,054,813 | 4,118,054,813 | ✅ |
| 1,000,000,000,000 | **37,607,912,018** | **37,607,912,018** | ✅ |

Rows above a billion use a second method, `count_fast` (Lucy Hedgehog's version of Legendre's counting idea). It counts primes without listing them, in about $n^{3/4}$ steps: a trillion takes about 4 seconds. Both methods agree at one billion.

How mathematicians got further: Meissel counted to $10^9$ by hand in the 1870s (off by 56), Lehmer reached $10^{10}$ on a computer in 1959, Lagarias, Miller and Odlyzko reached $4 \times 10^{16}$ in 1985, and Deléglise and Rivat reached $10^{20}$ in 1996 (13 days on a DEC Alpha). Bohman's 1972 value of $\pi(10^{13})$ turned out 941 too small, which is why we check with two methods. Today the free program [primecount](https://github.com/kimwalisch/primecount) runs these algorithms. Sources in §17.

- **Every number from 0 to one million:** `is_prime` and the generator agree with plain trial division and with sympy. Zero errors.
- **Every turn length from 1 to 1000:** the generator returns the same 78,498 primes in the same order.
- **Up to 100 million:** number-for-number match with an independent sieve.
- **Up to one billion:** the count matches the published value, and the last prime below a billion is **999,999,937**.
- **Up to one trillion:** 37,607,912,018 primes, matching the published value (OEIS A006880). The last prime below a trillion is **999,999,999,989**. You can run the same count in your browser in the article: it counts live up to $10^{14}$ (346,065,536,839 at $10^{13}$ and 3,204,941,750,802 at $10^{14}$, both checked against OEIS), and for $10^{15}$ to $10^{20}$ it shows the published count, Gauss's estimate li(x), and the last prime below each power, tested in the browser with Miller–Rabin. A second tool lists up to 1000 primes in any range up to $10^{24}$ using only the 8 columns 30k + r, so it tests about 27% of the numbers.
- **The last 1000 primes below a billion:** [`results/last_1000_primes_below_1e9.txt`](results/last_1000_primes_below_1e9.txt), from 999,979,129 to 999,999,937, each checked by sympy.

**The eight columns up to a billion:**

| Column | Primes |
|---:|---:|
| 1 | 6,355,189 |
| 7 | 6,356,475 |
| 11 | 6,356,197 |
| 13 | 6,356,062 |
| 17 | 6,355,839 |
| 19 | 6,354,987 |
| 23 | 6,356,436 |
| 29 | 6,356,346 |

The largest and smallest columns differ by 1,488 out of 6.36 million, **0.02%**, and the gap shrinks as the range grows (0.06% at 100 million). This is **Dirichlet's theorem** (1837): primes spread evenly across the red columns in the long run. The interactive page runs the same count to a billion in your browser in a few seconds.

**The eight columns, counted one by one up to a trillion** (`count_columns`, the same Lucy method with one table per column; a trillion takes about 35 minutes):

| Column | $10^{9}$ | $10^{10}$ | $10^{11}$ | $10^{12}$ |
|---:|---:|---:|---:|---:|
| 1 | 6,355,189 | 56,878,661 | 514,751,823 | 4,700,968,833 |
| 7 | 6,356,475 | 56,881,453 | 514,763,437 | 4,701,002,681 |
| 11 | 6,356,197 | 56,882,858 | 514,765,307 | 4,700,992,147 |
| 13 | 6,356,062 | 56,883,199 | 514,753,678 | 4,700,984,929 |
| 17 | 6,355,839 | 56,882,586 | 514,754,900 | 4,700,994,319 |
| 19 | 6,354,987 | 56,879,810 | 514,749,730 | 4,700,977,077 |
| 23 | 6,356,436 | 56,882,425 | 514,755,769 | 4,700,994,974 |
| 29 | 6,356,346 | 56,881,516 | 514,760,166 | 4,700,997,055 |
| **Total + 3 (for 2, 3, 5)** | **50,847,534** | **455,052,511** | **4,118,054,813** | **37,607,912,018** |
| Largest − smallest | 1,488 (0.0234%) | 4,538 (0.0080%) | 15,577 (0.0030%) | 33,848 (0.0007%) |

Each total matches the published prime count (OEIS A006880), so no prime above 5 falls outside the 8 columns, and none is counted twice. The gap between columns shrinks from 0.02% at a billion to **0.0007%** at a trillion: this is **Dirichlet's theorem** (1837), primes spread evenly over the columns in the long run.

A small, real effect shows too: columns 1 and 19 are the two smallest in every row. They are the columns of perfect squares (every square that has no factor 2, 3 or 5 ends in column 1 or 19), and primes in these columns lag slightly behind the others. Mathematicians call this **Chebyshev's bias** (1853); Rubinstein and Sarnak measured it in 1994. The lag stays tiny and does not change the even split.

Full results: [`results/results.md`](results/results.md)

## 9. Which column wins? Chebyshev's race

The columns are nearly level but not exactly, and the small gap has a pattern:

| Per turn | Columns (up to one million) | Leader |
|---:|---|---|
| 3 | 1: 39,231 · 2: 39,266 | 2 |
| 4 | 1: 39,175 · 3: 39,322 | 3 |
| 10 | 1: 19,617 · 3: 19,665 · 7: 19,621 · 9: 19,593 | 3 |

Each time, **the column whose number is not a square** mod m leads. Across 998 turn lengths (3 to 1000), non-square columns won in **921 (92%)**. This is **Chebyshev's bias** (1853), explained by Rubinstein and Sarnak in 1994.

## 9b. Twins on the cylinder: only three families

Twin primes are two primes 2 apart, like 11 and 13. On the cylinder, after (3, 5) and (5, 7), **every** pair falls into one of three families mod 30, because p and p + 2 must both sit in red columns:

| Family | Example | To one million |
|---|---|---:|
| 30k + 11 | 11, 13 | 2,736 |
| 30k + 17 | 17, 19 | 2,734 |
| 30k + 29 | 29, 31 | 2,697 |
| Start | (3, 5), (5, 7) | 2 |
| **Total** | | **8,169** |

The last pair below a million: 999,959 and 999,961. Twins thin out (35 below a thousand, 205 below ten thousand, 1,224 below a hundred thousand) but never vanish. **In the interactive journey** you can draw them on the cylinder and tap any dash to see its pair.

### Latest research on twins

The question, whether infinitely many primes are 2 apart, is still open. What has been proved is weaker: **some fixed gap recurs forever**, and that gap keeps shrinking:

| Year | Who | Gap that recurs forever | Status |
|---|---|---:|---|
| 2013 | Yitang Zhang | 70,000,000 | refereed |
| 2013 | Polymath | 4,680 | refereed |
| 2013 | James Maynard | 600 | refereed |
| 2014 | Polymath 8b | **246** | **refereed, smallest confirmed** |
| 30 Aug 2026 | OpenAI (GPT-6 Astra model) | 186 | preprint, Lean check resting on stated assumptions |
| 31 Aug 2026 | Julia Stadlmann | 240 | arXiv preprint |
| 2 Sep 2026 | Zhao Song and Song Yue | 236 | preprint |
| 3 Sep 2026 | Axiom Math | 212 | preprint, checked with AxiomProver |

**What it means:** in roughly one week at the end of summer 2026, four groups announced numbers below 246, two of them with AI help; the smallest is 186. None is refereed yet, so the confirmed figure is still 246. Getting to 2 needs a new idea, because sieve methods hit the **parity problem**: they cannot tell numbers with an odd number of prime factors from those with an even number.

**Records:** the largest known twin primes are **2996863034895 × 2¹²⁹⁰⁰⁰⁰ ± 1**, each with 388,342 digits (2016). Below 10¹⁸ there are 808,675,888,577,436 twin pairs.

**In the spiral:** the **Twins** button colours the twins by their three families on any shape: flat, cone, cylinder or landscape. Try the cylinder with 30 per turn: only three pairs of columns light up.

## 10. Four open conjectures, tested to one million

| Conjecture | Question | What we tried | Result |
|---|---|---|---|
| **Goldbach** (1742) | Is every even number above 2 a sum of two primes? | 499,999 even numbers | No exception. Hardest: 503,222 = 523 + 502,699 |
| **Legendre** | Is there always a prime between n² and (n+1)²? | n from 1 to 999 | No exception. The emptiest interval has 2 primes |
| **n² + 1** | Are there infinitely many primes n² + 1? | n up to one million (numbers to 10¹²) | 54,110 primes, and the count keeps growing |
| **Mersenne** | Are there infinitely many primes 2ᵖ − 1? | p up to 5000, Lucas–Lehmer test | 20 found, the largest 2⁴⁴²³ − 1 |

**No exception up to a million is not a proof.** All four remain open. Goldbach has been checked by computer to 4 × 10¹⁸. Only 52 Mersenne primes are known; the largest, **2¹³⁶²⁷⁹⁸⁴¹ − 1** with 41,024,320 digits, was found in October 2024 by GIMPS.

Code: [`conjectures.py`](conjectures.py) · Output: [`results/conjectures.txt`](results/conjectures.txt)

## 11. Is there a magic formula?

**No polynomial** like an² + bn + c gives only primes; this is proved. Even Euler's fails at 40.

There is, though, an exactly correct formula built on **Wilson's theorem** (n + 1 is prime exactly when n! leaves remainder n mod n + 1):

$$f(n) = 2 + (n-1)\left\lfloor \frac{n! \bmod (n+1)}{n} \right\rfloor$$

It returns n + 1 when that is prime and 2 otherwise: every prime and nothing else. We checked it for every n up to 2999. It is useless in practice: reaching primes near a billion means computing (one billion)!, a number with more than 8 billion digits.

The wheel formula is **practical** but needs a condition; Wilson's is **exact** but impractical. No known formula is both, and that is one of the big open questions.

## 12. Why primes matter

- **Security online:** multiplying two large primes is easy, factoring the product is very hard. RSA rests on this. The interactive page lets you try it: two more digits make factoring about 10 times more work. Real RSA keys use primes of about 300 digits.
- **Computing:** error-correcting codes, hash tables, random number generators.
- **Nature:** periodical cicadas emerge every 13 or 17 years, both prime.
- **Mathematics itself:** simple questions about primes drove the invention of deep tools in analysis and algebra.

## 13. What's new

| Year | Who | What |
|---|---|---|
| 2004 | Ben Green and Terence Tao | The primes contain arithmetic progressions of any length, like 5, 11, 17, 23, 29 |
| 2013 | Yitang Zhang | First proof that bounded gaps (under 70 million) between primes recur forever |
| 2013 | Harald Helfgott | Weak Goldbach: every odd number above 5 is a sum of three primes |
| 2014 | James Maynard and Polymath | The recurring gap brought down to 246 |
| 2024 | Larry Guth and James Maynard | First improvement in decades on zeros of the zeta function, a step toward the Riemann hypothesis; published in Annals of Mathematics, 2026 |
| 2024 | Ben Green and Mehtaab Sawhney | Infinitely many primes p² + 4q² with p and q prime |
| 2024 | GIMPS · Luke Durant | Largest known prime: 2¹³⁶²⁷⁹⁸⁴¹ − 1, with 41,024,320 digits |
| 2024–2025 | Craig, van Ittersum and Ono | New ways to detect primes through integer partitions instead of division |
| Aug–Sep 2026 | OpenAI, Stadlmann, Song–Yue, Axiom | Four preprints lowering the recurring gap from 246 to 186, 240, 236 and 212. Not yet refereed (details in the twins section) |
| Nov 2026 | Levent Alpöge, with Claude | A proof of the Riemann hypothesis and its generalisation to Dirichlet L-functions, released as about 17 million lines of Lean. The Lean FRO and Mathlib stated full confidence in it; a complete human-written account is still awaited |

## 14. Still unsolved

| Problem | Since | Question |
|---|---|---|
| Riemann hypothesis | 1859 | Do all non-trivial zeros of zeta lie on one line? A Lean proof was announced in November 2026 and verified by computer; a full human account, peer-reviewed publication and the Clay Institute's prize decision are pending |
| Goldbach | 1742 | Is every even number above 2 a sum of two primes? True to 4 × 10¹⁸ |
| Twin primes | 1849 | Infinitely many primes 2 apart? Proven and refereed: a gap ≤ 246; 2026 preprints claim down to 186. The obstacle is the parity problem of sieve methods |
| Legendre | 1912 (Landau) | A prime between every two consecutive squares? |
| n² + 1 | 1912 (Landau) | Infinitely many such primes? |
| Mersenne | — | Infinitely many primes 2ᵖ − 1? We know 52 |
| Odd perfect numbers | — | Does one exist? Every known perfect number is even and tied to a Mersenne prime |

## 15. What did we really discover?

Honestly: **nothing new to mathematics**, and that's fine. We reached important results on our own:

| What we noticed | Its name | Since |
|---|---|---|
| Lines of primes on the spiral | Ulam / Sacks spiral | 1963 / 1994 |
| A prime-rich curve | Euler's polynomial | 1772 |
| Red columns = φ(m) | Euler's totient | 1763 |
| Skipping empty columns | Wheel factorisation, sieve of Eratosthenes | antiquity |
| Columns even out | Dirichlet's theorem | 1837 |
| Non-square columns lead | Chebyshev's bias | 1853 |
| The count below a billion | The prime-counting function π(x) | computed over a century ago |

The real lesson: mathematics is not memorising results but a way of thinking. **Draw, notice, ask why, experiment, then verify.** Every step of this article followed that order.

## 16. Try it yourself

How this project decides and measures quality: [`PROJECT.md`](PROJECT.md).


| Page | What's in it |
|---|---|
| [`docs/island.html`](docs/island.html) | Kids' explore mode, 6 worlds (island, village, under the sea, bug garden, space, North Pole): move Primo in every direction, collect primes, dodge composite traps, open chests of facts, solve a prime puzzle per world, zap monsters by their smallest prime factor, earn up to 3 stars. Each world adds a challenge (flying crows, oxygen, fast bugs, gliding, ice). Saves your spot automatically |
| [`docs/kids.html`](docs/kids.html) | For children: an 11-station island quest with Primo the robot: blocks, a sieve, bubble catching, puzzles, a speed race, factor trees, a boss maze, crystals, badges and a certificate, in Arabic and English |
| [`docs/index.html`](docs/index.html) | The whole journey in Arabic and English, a live experiment in every chapter, every conjecture testable, and a count to a billion in the browser |
| [`docs/spiral.html`](docs/spiral.html) | Spiral to one million; 3D cone, cylinder and landscape; sequence colouring; lines between primes; column counts; comparing turn lengths 1–1000 (Arabic interface) |
| [`docs/lesson.html`](docs/lesson.html) | A 13-part lesson: rectangles, factorisation, sieve, Euclid, 6n ± 1, Fermat, Goldbach, Riemann, quiz (Arabic) |

Python 3.8 or later, no libraries needed:

```bash
python prime_wheel.py        # quick examples, and every prime up to 20 million
python verify.py             # every check in this article, to a billion (about 30 s)
python verify.py 1e7         # faster, to 10 million
python conjectures.py        # the four conjectures and Chebyshev's race (about 2 min)
```

**Questions to think about**

1. With 44 = 2² × 11 per turn, how many empty columns? More or fewer than with 42?
2. Why does 31 per turn have no empty column?
3. With 6 per turn, every prime after 3 is in two columns. Which, and how do they relate to 6n ± 1?
4. If 30 per turn skips 73% of numbers, how much does 30030 = 2 × 3 × 5 × 7 × 11 × 13 skip?

## 17. References

- Ulam, S. et al. (1964). *A Visual Display of Some Properties of the Distribution of Primes*. American Mathematical Monthly.
- Sacks, R. (1994). [Number Spiral](https://numberspiral.com/).
- Rubinstein, M. & Sarnak, P. (1994). *Chebyshev's Bias*. Experimental Mathematics 3(3).
- Granville, A. & Martin, G. (2006). *Prime Number Races*. American Mathematical Monthly 113(1).
- Oliveira e Silva, T., Herzog, S. & Pardi, S. (2014). *Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10¹⁸*. Mathematics of Computation 83.
- Zhang, Y. (2014). *Bounded gaps between primes*. Annals of Mathematics 179.
- Maynard, J. (2015). *Small gaps between primes*. Annals of Mathematics 181.
- Green, B. & Sawhney, M. (2024). [*Primes of the form p² + nq²*](https://arxiv.org/abs/2410.04189). arXiv:2410.04189.
- Guth, L. & Maynard, J. (2026). [*New large value estimates for Dirichlet polynomials*](https://annals.math.princeton.edu/2026/203-2/p06). Annals of Mathematics 203.
- Stadlmann, J. (2026). [*Bounded gaps between primes*](https://arxiv.org/abs/2608.31126). arXiv:2608.31126 (preprint).
- OpenAI (2026). [*Improved Short Gaps Between Primes*](https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf) and [PrimeGaps186](https://github.com/openai/PrimeGaps186). Preprint.
- Axiom Math (2026). [*A New Bound for Small Gaps Between Primes*](https://primegaps.axiommath.ai/bgp212.pdf). Preprint.
- [The Prime Pages: Twin primes](https://t5k.org/top20/page.php?id=1), the record list of largest known twins.
- Song, Z. & Yue, S. (2026). [*Bounded Gaps Between Primes: An Upper Bound of 236*](https://eprint.iacr.org/2026/1893). Preprint.
- Alpöge, L. (2026). Announcement of a proof of the Riemann hypothesis with a Lean archive, 20 November 2026; Lean FRO and Mathlib joint statement, 21 November 2026.
- [OEIS A006880](https://oeis.org/A006880): number of primes below 10ⁿ.
- Legendre, A.-M. (1808). *Essai sur la théorie des nombres*, 2nd ed.: the counting idea behind `count_fast`.
- Lagarias, J. C., Miller, V. S. & Odlyzko, A. M. (1985). [*Computing π(x): the Meissel–Lehmer method*](https://www.ams.org/mcom/1985-44-170/S0025-5718-1985-0777285-5/). Mathematics of Computation 44, 537–560.
- Lagarias, J. C. & Odlyzko, A. M. (1987). [*Computing π(x): an analytic method*](https://dept.math.lsa.umich.edu/~lagarias/doc/compute.pdf). Journal of Algorithms 8. Includes the history of computing π(x).
- Deléglise, M. & Rivat, J. (1996). [*Computing π(x): the Meissel, Lehmer, Lagarias, Miller, Odlyzko method*](https://www.ams.org/journals/mcom/1996-65-213/S0025-5718-96-00674-6). Mathematics of Computation 65, 235–245.
- Deléglise, M. (1996). [*New values of π(x)*](https://t5k.org/notes/md6-96.html), including π(10²⁰). The Prime Pages.
- Walisch, K. [*primecount*](https://github.com/kimwalisch/primecount): open-source implementations of the Deléglise–Rivat and Gourdon algorithms.
- Weisstein, E. W. [*Prime Counting Function*](https://mathworld.wolfram.com/PrimeCountingFunction.html). MathWorld.
- [GIMPS](https://www.mersenne.org/): the Great Internet Mersenne Prime Search.
- Gauss, C. F. (1849). Letter to J. F. Encke, 24 December 1849, on the density of primes (estimate from 1792–93).
- Legendre, A.-M. (1798). *Essai sur la théorie des nombres*: the estimate x / (ln x − 1.08366).
- Chebyshev, P. L. (1852). *Mémoire sur les nombres premiers*. Journal de Mathématiques Pures et Appliquées 17.
- Riemann, B. (1859). *Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse*. Monatsberichte der Berliner Akademie.
- Hadamard, J. (1896). *Sur la distribution des zéros de la fonction ζ(s) et ses conséquences arithmétiques*. Bulletin de la SMF 24.
- de la Vallée Poussin, C.-J. (1896). *Recherches analytiques sur la théorie des nombres premiers*. Annales de la Société scientifique de Bruxelles 20.
- Littlewood, J. E. (1914). *Sur la distribution des nombres premiers*. Comptes Rendus 158.
- Selberg, A. (1949). [*An elementary proof of the prime-number theorem*](https://www.jstor.org/stable/1969455). Annals of Mathematics 50(2), 305–313.
- Erdős, P. (1949). [*On a new method in elementary number theory which leads to an elementary proof of the prime number theorem*](https://static.renyi.hu/~p_erdos/1949-02.pdf). PNAS 35(7), 374–384.
- Goldfeld, D. (2004). [*The elementary proof of the prime number theorem: an historical perspective*](https://www.math.columbia.edu/~goldfeld/ErdosSelbergDispute.pdf).

---

<sub>Made with the help of Claude by Anthropic. For education. Code and article under the MIT licence. Share it, change it, teach with it.</sub>
