*Interactive version (English and Arabic): [paper.html](https://mokhtarawwad.github.io/discover-primes/paper.html) · Arabic: [REPORT.ar.md](REPORT.ar.md)*

Educational scientific report · 29 December 2026

# The 30-column rule for primes: from a spiral to the prime number theorem

Mokhtar Awwad, with the help of Claude by Anthropic · [github.com/mokhtarawwad/discover-primes](https://github.com/mokhtarawwad/discover-primes)

> **Status of this work:** This is an educational report, not a new research paper. Every mathematical result here is known and published. What the report adds is a path to discovering them, interactive tools, and checks anyone can re-run.

### Abstract

We started from a picture of the Sacks spiral and asked: does the distribution of primes have a structure that can be turned into a rule? We wrapped the numbers on a cylinder with `m` numbers per turn, sorted its columns into red, yellow and empty, and found that the number of red columns equals `φ(m)`, which we checked for every `m` from 1 to 1000. From this we wrote the rule `p = 30k + r` with a test, then a version 2 with shifted columns and bigger wheels. The rule reproduced the published prime counts exactly up to `10^14`, and we used it to test four conjectures up to one million. Finally we compared it with the prime number theorem: the rule gives every prime exactly; the theorem gives their number approximately and at once. All results are known: wheel factorisation, Dirichlet's theorem and Chebyshev's bias.

> **In plain words:** We lined the numbers up in rows of 30 and found that primes only live in 8 of the columns. That makes searching for them about 4 times faster, but it does not remove the need to test each number in those columns.

## 1. The question

A prime is a number above 1 divisible only by 1 and itself. Two old questions: is there a rule that gives every prime? And how many primes are there up to a number `x`? We write the second as `π(x)`; for example `π(100) = 25`.

> **In plain words:** We want to know where the primes are, and how many there are.

## 2. What was already known

| Result | What it says | Who and when |
|---|---|---|
| Infinitely many primes | The list never ends | Euclid, about 300 BC |
| Sieve and wheel | Cross out multiples; skip multiples of 2, 3 and 5 | Eratosthenes, about 240 BC |
| `φ(m)` | How many numbers up to `m` share no factor with `m` | Euler, 1763 |
| Columns even out | Each red column gets an equal share of primes | Dirichlet 1837; de la Vallée Poussin 1896 |
| Chebyshev's bias | Non-square columns usually lead | Chebyshev 1853; Rubinstein and Sarnak 1994 |
| Prime number theorem | `π(x) ≈ x / ln x ≈ li(x)` | Guessed by Gauss and Legendre; proved 1896 |
| Counting without listing | Computing `π(x)` without finding every prime | Legendre 1808, Meissel, Lehmer, LMO 1985, Deléglise–Rivat 1996 |

> **In plain words:** Everything we found was found before by great mathematicians. The value of our work is that we reached it step by step ourselves, and anyone can repeat it.

## 3. Method

### 3.1 The cylinder and the column law

Place 1, 2, 3, … on a cylinder with `m` columns, so `n` falls in column `n mod m`. A column is **red** if its number shares no factor with `m`, **yellow** if it holds exactly one prime, a prime dividing `m`, and **empty** if it holds no prime.

`red = φ(m),   yellow = ω(m),   empty = m − φ(m) − ω(m)`

where `ω(m)` counts the distinct primes dividing `m`. **Why:** if a column's number shares a factor `d > 1` with `m`, every number in that column is divisible by `d`, so it can be prime only if it is `d` itself and `d` is prime. Example: `m = 42` has 12 red columns, 3 yellow (for 2, 3 and 7) and 27 empty.

> **In plain words:** If the column number is even and the turn length is even, every number in that column is even, so no prime lives there except 2. The same goes for 3, 5 and the rest. [Try it →](index.html#c4)

### 3.2 The rule

With `m = 30 = 2 × 3 × 5` only 8 red columns remain:

`p = 30k + r,   r ∈ {1, 7, 11, 13, 17, 19, 23, 29}`

Not every value is prime (`49 = 7 × 7`), so we add a test: divide by the primes from 7 up to `√p`, or use the Miller–Rabin test, which is deterministic for every `n < 3.3 × 1024` with the first 13 primes as bases.

### 3.3 Version 2: shifted columns and bigger wheels

To start from any number `N` instead of zero, we test only `N + d` where:

`d ≡ r − N (mod m),   gcd(r, m) = 1`

Adding 7, then 11, gives the wheel 210 (48 columns), then 2310 (480 columns).

### 3.4 Counting without listing

The sieve lists every prime, so in the browser it stops around a billion. Beyond that we used the Lucy Hedgehog algorithm, a form of Legendre's idea: count what remains after removing multiples, in about `n^3/4` steps.

> **In plain words:** The rule says "only look here", and the test says "prime or not". For counting far out we use a trick that counts without writing every number down.

## 4. Results

### 4.1 The column law

True for every `m` from 1 to 1000 with the primes up to one million (1000 of 1000). The emptiest turn is `m = 840`: 76.7% of its columns are empty. 169 turn lengths have no empty column: length 1 and the 168 primes up to 1000.

### 4.2 Prime counts

| Up to | Our count | Method | Published |
|---|---|---|---|
| 10^6 | 78,498 | rule + sieve | ✅ |
| 10^9 | 50,847,534 | rule + segmented sieve | ✅ |
| 10^12 | 37,607,912,018 | counting without listing | ✅ |
| 10^13 | 346,065,536,839 | counting without listing | ✅ |
| 10^14 | 3,204,941,750,802 | counting without listing | ✅ |

The last prime below a billion is 999,999,937, and below a trillion 999,999,999,989. Up to a billion the eight columns' shares differ by only 0.02%.

### 4.3 The race and the twins

Across 998 turn lengths (3 to 1000), non-square columns won in 921 (92%) up to one million. After (3, 5) and (5, 7), every twin pair falls into three families, with remainder 11, 17 or 29 mod 30: 2,736, 2,734 and 2,697 pairs, 8,169 in all up to one million.

### 4.4 Conjectures up to one million

| Conjecture | Result |
|---|---|
| Goldbach | 0 failures. Hardest case 503,222 = 523 + 502,699 |
| Legendre | 0 failures for every n up to 1000 |
| `n² + 1` | 54,110 primes for n up to one million, and no end in sight |
| Mersenne | 20 primes with exponent up to 5000 |

### 4.5 Distances after powers of 10, and version 2

Across 12,848 primes after `10^k` (`10^6` to `10^24`), the distances fell into 8 classes mod 30, about 12.5% each, as the shifted columns predict. The distances themselves are prime 20% of the time, against 21% for small numbers of the same kind, so there is no pattern there. Version 2 gave the same 36,249 primes as sympy in the million numbers after `10^12`, testing 26.7%, 22.9% and 20.8% of the numbers with the wheels 30, 210 and 2310.

> **In plain words:** The rule never got a number wrong, from 1 to 100 trillion. And no conjecture failed up to one million. [Try it →](index.html#c6)

## 5. Verification

Every number was checked in at least two independent ways: (1) every number up to one million against plain trial division and the sympy library; (2) a number-for-number match with an independent sieve up to 100 million; (3) the counts up to `10^14` against the published values in OEIS A006880; (4) the last 1000 primes below a billion against sympy; (5) the two methods (sieve and counting without listing) agree at one billion. To re-run: python3 verify.py and python3 conjectures.py.

> **In plain words:** We trusted no number until it matched another source. In 1972 a published value of `π(10^13)` later turned out 941 too small; that is why we check twice.

## 6. Comparison with the prime number theorem

|  | Our rule | Prime number theorem |
|---|---|---|
| Gives | every prime and the exact count | the count, approximately |
| At a billion | 50,847,534 | `x / ln x` = 48,254,942 (5.1% low); `li(x)` = 50,849,235 (1,701 high) |
| At a trillion | 37,607,912,018 | `li(x)` = 37,607,950,281 (0.0001% high) |
| Speed | grows with x | instant |

With Selberg's formula we computed `(Σ ln²p + Σ_pq≤x ln p ln q − 2x ln x) / x`: it stayed near −4.67 up to two million, bounded as the formula says.

> **In plain words:** Our rule counts the trees one by one; the theorem describes the forest from afar. Their agreement is evidence that both are right. [Try it →](index.html#c6b)

## 7. Limitations

- The rule cannot drop the test: each bigger wheel saves less than the last (26.7% to 22.9% to 20.8%).
- It does not predict the next prime; it only narrows the candidates.
- Counting without listing needs memory that grows with `√x`, so the browser stops at `10^14`. Values from `10^15` to `10^20` are quoted from published work.
- Testing conjectures up to one million does not prove them.

## 8. Conclusion

From a picture of a spiral we reached a rule that gives every prime exactly while testing about a quarter of the numbers, the column law `red = φ(m)`, and the prime counts up to `10^14`. All of it is known, but the path is good for teaching: every step can be seen, tried and checked.

## References

- Euler, L. (1763). Theoremata arithmetica nova methodo demonstrata (the totient φ).

- Dirichlet, P. G. L. (1837). Beweis des Satzes, dass jede unbegrenzte arithmetische Progression… unendlich viele Primzahlen enthält.

- Legendre, A.-M. (1798; 2nd ed. 1808). Essai sur la théorie des nombres.

- Chebyshev, P. L. (1852). Mémoire sur les nombres premiers. Journal de Mathématiques Pures et Appliquées 17.

- Riemann, B. (1859). Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse.

- Hadamard, J. (1896). Sur la distribution des zéros de la fonction ζ(s) et ses conséquences arithmétiques. Bulletin de la SMF 24.

- de la Vallée Poussin, C.-J. (1896). Recherches analytiques sur la théorie des nombres premiers. Annales de la Société scientifique de Bruxelles 20.

- Selberg, A. (1949). An elementary proof of the prime-number theorem. Annals of Mathematics 50(2), 305–313. [↗](https://www.jstor.org/stable/1969455)

- Erdős, P. (1949). On a new method in elementary number theory which leads to an elementary proof of the prime number theorem. PNAS 35(7), 374–384. [↗](https://static.renyi.hu/~p_erdos/1949-02.pdf)

- Lagarias, J. C., Miller, V. S. & Odlyzko, A. M. (1985). Computing π(x): the Meissel–Lehmer method. Mathematics of Computation 44, 537–560. [↗](https://www.ams.org/mcom/1985-44-170/S0025-5718-1985-0777285-5/)

- Deléglise, M. & Rivat, J. (1996). Computing π(x): the Meissel, Lehmer, Lagarias, Miller, Odlyzko method. Mathematics of Computation 65, 235–245. [↗](https://www.ams.org/journals/mcom/1996-65-213/S0025-5718-96-00674-6)

- Rubinstein, M. & Sarnak, P. (1994). Chebyshev's bias. Experimental Mathematics 3(3).

- Sorenson, J. & Webster, J. (2017). Strong pseudoprimes to twelve prime bases. Mathematics of Computation 86, 985–1003.

- Oliveira e Silva, T., Herzog, S. & Pardi, S. (2014). Empirical verification of the even Goldbach conjecture… up to 4·10¹⁸. Mathematics of Computation 83.

- Sacks, R. (1994). Number Spiral. [↗](https://numberspiral.com/)

- OEIS A006880: number of primes below 10ⁿ. [↗](https://oeis.org/A006880)

- Full list in the [README](https://github.com/mokhtarawwad/discover-primes#17-references).

Made with the help of Claude by Anthropic. MIT licence.
