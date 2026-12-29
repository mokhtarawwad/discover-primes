# Project notes: principles, goals, evidence

How decisions in this project are made, how success is measured, and what has been checked.

## Design principles (durable)

1. **Discover before naming.** Every idea starts as a picture or an experiment; the textbook name comes after the reader has seen the pattern.
2. **Every claim is checkable.** Numbers come from code in this repository and are re-run by `verify.py`. Open problems are called open; preprints are called unrefereed; nothing is claimed as new mathematics.
3. **Simple to deep, one idea per step.** Four stops (start, patterns, formula, frontier); each chapter adds exactly one idea.
4. **Hands on.** Every chapter and every kids' station has a live interaction, not just text.
5. **Two languages, equal.** English by default, Arabic complete; no string left untranslated in either.
6. **Works anywhere.** A phone at 360 px, no install, no account, no tracking; libraries only where they do real work (three.js for 3D).
7. **Children learn by playing.** The kids' page follows game-design basics: a story and a goal (11 crystals), a map of progress, immediate feedback, a gentle difficulty curve ending in a boss, collectibles (stars, crystals, badges) and a celebration on success, while every station stays open to play in any order.

## Goals and how they are measured

| Goal | Measure | Target | Result |
|---|---|---|---|
| Correct mathematics | Prime counts to 10ⁿ match the published values (OEIS A006880) | all, to 10⁹ | ✅ 9 of 9, to 1,000,000,000 (`results/results.md`) |
| Correct code | `is_prime` and the generators against independent trial division, every n | 0 errors to 10⁶ | ✅ 0 errors |
| Column law | φ(m) red, ω(m) yellow, rest empty | m = 1…1000 | ✅ 1000 of 1000 |
| Twin families | counts per family to 10⁶ | match computation | ✅ 2,736 / 2,734 / 2,697 + 2 = 8,169 |
| Interactive coverage | chapters / stations with a live experiment | 100% | ✅ 14 of 14 chapters, 11 of 11 stations |
| Bilingual | Arabic strings left on the English pages | 0 | ✅ 0 on all four pages (`results/audit.md`) |
| Mobile | horizontal overflow at 360 px | 0 px | ✅ 0 px on all pages, both languages |
| Robustness | JavaScript errors on load, 360 and 820 px, both languages | 0 | ✅ 0 |
| Speed | page load on a local server | < 1 s | ✅ 0.1–0.7 s |
| Tap targets | controls smaller than 32 px at 360 px | 0 outside number grids | ⚠️ only grid cells of 1–100 boards (sieve, twins, six) fall below; kept for overview, each still tappable |

## Empirical checks (how to re-run)

```bash
python verify.py                      # mathematics, to one billion (~30 s)
python conjectures.py                 # conjectures and Chebyshev's race (~2 min)
python -m http.server -d docs 8000 &  # then:
python tests/audit.py http://localhost:8000   # page audit (needs playwright)
```

Research claims on recent results (Riemann hypothesis proof announcement, 2026 prime-gap preprints, record primes) were checked against primary sources on 29 December 2026; see the references in the article.

## Evidence log (new ideas)

| Date | Idea | Evidence | Verdict |
|---|---|---|---|
| 2026-12-29 | 2D island explore mode with enemies (`island.html`) | Meta-analyses: digital game-based STEM learning shows a moderate effect (ES 0.667, 33 studies, Wang et al. 2022), but for children with maths difficulties videogames added nothing over digital drill (Benavides-Varela et al. 2020). So the maths must sit inside the core loop, not beside it: every pickup is a prime/not-prime decision and every enemy is beaten by its smallest prime factor. Scripted playthrough: 0 errors, movement by keys and touch pad, trap, chest, 10 gems open the gate, monster quiz, win, all pass; ship reachable from the start (map search). | **Test**: with one child, 10 minutes. Pass mark: starts a second island unprompted, and gets at least 8 of 10 in the Race station afterwards. |
| 2026-12-29 | 5 new worlds, 5 puzzles, stars, auto-save (`island.html`) | Same evidence as above: the maths stays in the core loop (prime pickups, factor combat, one prime puzzle per world). Variety per world (oxygen, gliding, ice, fast or flying enemies) targets replay. Scripted run: all 6 worlds load, move, puzzles reject a wrong answer with a hint and accept the right one, gate opens, 3 stars, save and resume after reload, 0 errors. | **Test**: same child test; extra pass mark: plays a second world unprompted. |
