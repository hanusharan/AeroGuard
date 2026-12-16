# One-week scientific review · 16–22 December 2026

[Manuscript](Manuscript.md) · [Design before execution](Protocol.md) · [Results](results.txt) · [Data](continuations.csv)

This document records the revision decisions. It does not reconstruct a missing historical plan or imply that any reviewer approved the changes. The original development record remains incomplete. No private correspondence is reproduced.

## Final edit register

| Problem raised | Action taken | Remaining evidence |
|---|---|---|
| Authorship and pull-request approval | Separate the owner's reported initiation, Claude's development and ChatGPT's design, execution and drafting. Keep commit history. | Owner must correct or confirm each role from contemporaneous evidence. Approving a change alone does not establish implementation. |
| Missing build plan or untracked work | Record a prospective protocol before this run, dependency paths, output digest and independent calculation method below. | No assertion that all historical files survive. No backdated agent instructions. |
| Unclear writing and inflated title | Lead with one question, one experiment and denominators. Define the outcome, units, AP, ties and model differences. Move older analyses to a linked record. | Author should explain each section without reading it aloud. |
| Motivation, publication pressure and portfolio credibility | Make the model's failure to improve ranking a reported result. Preserve the earlier DOI only as history. No new publication, prestige or peer-review claim. | Decide if the work merits submission after an oral defense. Detector scores and speculative watermark claims provide no authorship evidence. |
| Unnecessary AI and resource cost | Compare angle, rate, integration and forest. Report paired differences and computational operations. | No measured cost, energy or timing claims. Benchmark only if claiming practical advantage. |
| Simulator contamination and scarce data | Define the label as a modeled peak crossing. Separate structural assumptions, numerical checks and empirical validation. | Independent, licensed measurements are missing. Additional simulations cannot supply them. No general claim about the feasibility of CFD. |
| Existing horns, shakers and envelope protection | Remove deployment objective and distinguish forecasting from protection. | No device comparison, aircraft integration or pilot study. |
| Determinism, nuisance alerts and conflicting commands | Report false counts, exposure and misses alongside lead in historical tests. Distinguish fixed inference from system assurance. | No regulatory conclusion, acceptable alarm budget or safety claim. |
| Personal mastery and foundations | Provide the seven-day exercise below. | Only the owner can supply genuine understanding. |

Broad opinions about publishing volume, AI detection and the future of aviation have been excluded from the scientific claims. The testable concerns are addressed above.

## Build record

The pre-run design is commit a28fb46008305c1ffad9471bfd2cb549be289ab1. The experiment used Python 3.12.16, NumPy 2.3.5 and scikit-learn 1.8.0. Use the repository environment including Matplotlib for the imports in the historical trim and validation scripts. This version record is not a complete environment lock.

The computation uses the existing aircraft, aerodynamic, dynamics and integrator modules, the dataset event and path helpers, scripts/simulate.py, scripts/validate_physics.py and [checks.py](checks.py). Those nine local source files were compared with the branch after execution, ignoring trailing whitespace. No original training parquet files, fitted weights, credentials or private agent instructions enter this new calculation.

From a fresh checkout at the repository root, with no existing root-level continuations.csv, run

```sh
python -m revision2.checks
python -m revision2.verify
python -m revision2.continuations
sha256sum continuations.csv
cmp continuations.csv revision2/continuations.csv
```

The [generator](continuations.py) creates a new CSV at the checkout root and refuses to overwrite an existing one. The [verifier](verify.py) reads the committed CSV, checks split sizes, unique inputs, held-score signs and binary outcomes, and recomputes AP with tied groups using only the standard library. Do not use Python optimization flags that disable assertions. Compare the digest with [results.txt](results.txt). Compare numeric values and document any platform differences before drawing conclusions. The two calculations share the saved scores and do not independently validate the simulator.

Each CSV row is one history. Speed is initial m/s, step_deg is the first elevator increment, angle is absolute α in radians, linear and held are signed excesses in radians and forest is a probability. Labels are five-second binary outcomes. Blanks in training rows indicate uncomputed quantities. All 80 test rows contribute three outcomes each. The simple hold identity is a positive control. The pooled test uses 80 statistical units.

## Author's seven days

1. **16 December** — Read the abstract and write your original motivation and actual contribution from memory. Compare against dated commits. Mark uncertain points.
2. **17 December** — Read Anderson's *Introduction to Flight* on lift, drag, pitch and trim. Derive α = θ − γ and its time derivative. Explain why the simulator's lift peak may differ from measured stall.
3. **18 December** — Implement the rate forecast independently. Before checking the source, predict how it handles negative angles, equality and a reversal.
4. **19 December** — Run the checks and inspect the CSV. Pick a discordant history and explain why its predictions coincide. Derive the 58-error lower bound and explain why it does not bound AP.
5. **20 December** — Read the nearest prior studies. Record each target, input, horizon, split and alarm denominator. Explain what remains original, if anything.
6. **21 December** — Give a ten-minute defense without notes. Explain why hold AP is perfect, why return AP is undefined, why the 240 futures are dependent and why another forest could behave differently. Identify the result that would change your conclusion.
7. **22 December** — Verify each byline and claim, add a dated personal contribution statement and decide whether to share an exploratory portfolio. Keep any unverified claims out. External review and real-aircraft validation remain separate.

The [earlier revision roadmap](README.md) covers longer-term experiments. They are outside the completed short study.
