# Constructive Existence of Calibrated Local-Stochastic Volatility Models

**Adrien Portier** · Master's student in Actuarial Science, UCLouvain, Belgium

[![Paper PDF](https://img.shields.io/badge/Paper-PDF-b31b1b.svg)](paper/constructive-existence-of-calibrated-local-stochastic-volatility-models.pdf)
[![Hexagon](https://img.shields.io/badge/Hexagon-2612.13526v1-0d7a72.svg)](https://hexagonmath.org/2612.13526v1)
[![Zenodo](https://zenodo.org/badge/DOI/10.5281/zenodo.25846192.svg)](https://doi.org/10.5281/zenodo.25846192)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0008--5975--0419-A6CE39.svg)](https://orcid.org/0009-0008-5975-0419)
[![Code license: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-blue.svg)](LICENSE)
[![Paper license: CC BY 4.0](https://img.shields.io/badge/Paper_license-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

The [manuscript](paper/constructive-existence-of-calibrated-local-stochastic-volatility-models.pdf) constructs a calibrated local-stochastic volatility model directly from a grid of call prices. It propagates one conditional spot distribution along each simulated variance path, and the weighted average of those distributions matches the prescribed spot marginal at every grid date. The preprint is available on [Hexagon](https://hexagonmath.org/2612.13526v1) (`2612.13526v1`) and archived on [Zenodo](https://doi.org/10.5281/zenodo.25846192) (DOI `10.5281/zenodo.25846192`). An extension removing the $|\rho| \le 0.98$ correlation bound to cover every $\rho \in [-1, 1]$ via exponential clocks is available in the companion repository [`exponential-clock-lsv-calibration`](https://github.com/AdrienPortier/exponential-clock-lsv-calibration) ([Hexagon `2612.13564v1`](https://hexagonmath.org/2612.13564v1), Zenodo [`10.5281/zenodo.25849085`](https://doi.org/10.5281/zenodo.25849085)). This repository contains the [LaTeX source](paper/constructive-existence-of-calibrated-local-stochastic-volatility-models.tex), the [calibration code](code/exact_calibration.py), and the benchmark datasets.

## Coverage by volatility model

[Table 1 of the paper (PDF, page 6)](paper/constructive-existence-of-calibrated-local-stochastic-volatility-models.pdf#page=6) shows which guarantees are available for each model. **This paper** marks a result proved here. The bracketed references identify results from the state of the art and use the numbering of the manuscript. **Open** means that the paper identifies no proof for that case.

| Volatility | Existence of a calibrated model | Exact calls and calibrated limits | Uniqueness | Error bound for the leverage function |
| :--- | :--- | :--- | :--- | :--- |
| Heston | **This paper.** With Feller's condition, Dufetelle [15, 17]. Without Feller's condition, Liu [30] and Dufetelle [18]. | **This paper** | Open | Open |
| SABR, Bergomi with one factor | **This paper.** Dufetelle [15, 17] and Liu [30]. | **This paper** | Open | Open |
| Bergomi with several factors | **This paper.** Liu [30]. | **This paper** | Open | Open |
| Rough Bergomi | **This paper.** Liu [30]. | **This paper** | Open | Open |
| Capped, one factor | **This paper.** Dufetelle [15], Rubtsov [38], and Friz and Reisinger [22]. | **This paper.** Friz and Reisinger [22] on a lattice. | For a known initial spot, Rubtsov [38] when the largest volatility is at most 27/4 times the smallest. **This paper** when the volatility is flat at time zero. Otherwise open. For a regular random initial spot, Rubtsov [39]. | **This paper** for ρ = 0, a regular random initial spot, and a regular model. |
| Capped, several factors | **This paper** | **This paper** | With each factor capped, **This paper** uses an estimate from Rubtsov [39] to prove uniqueness from a regular random initial spot or when the volatility is flat at time zero. Otherwise open. | **This paper** for ρ = 0, a regular random initial spot, and a regular model. |
| Capped, rough | **This paper** | **This paper** | Open | **This paper** for ρ = 0, a regular random initial spot, and a regular model. |

A capped volatility is a smooth function of the factors or of a rough process and stays between two positive constants. The cited existence results allow −1 < ρ < 1, and most cover a random initial spot. In this paper a calibrated limit means that every limit point of the algorithm calibrates to the target.

## Conditions behind the guarantees

- **Exact calls at finite resolution.** For a strictly arbitrage-free grid and −0.98 ≤ ρ ≤ 0.98, the implicit calibration step has a unique solution. The grid calls are matched exactly for every number of simulated paths and every step size.
- **A calibrated continuous-time limit.** Starting from a known spot price, every limit point of the computed leverage is calibrated for −0.98 ≤ ρ ≤ 0.98 under the stated mesh and sampling conditions and with a regular local-volatility target bounded above and away from zero. The stochastic variance input only needs to be positive almost everywhere and integrable in time and expectation. This covers Heston without Feller's condition, as well as rough Bergomi, Bergomi and SABR variance inputs. It does not cover rough Heston, whose variance is equal to zero with positive probability at every positive date (Remark 1.1, after Bourdon and Jeannin [9]).
- **Uniqueness for several possibly degenerate factors.** For a smooth bounded variance profile bounded away from zero on a compact factor space, the calibrated law is unique under the paper's regularity conditions on the initial joint law, or when the variance profile and its derivatives converge to those of a constant at the entrance. The ratio of the variance bounds can be arbitrarily large. With a known initial spot, the flat-entrance case gives existence, uniqueness, and convergence of the leverage and bounded exotic prices to those of the unique calibrated model when the other convergence hypotheses hold. For a capped one-factor model, Rubtsov's uniqueness result [38] also gives this convergence under the combined hypotheses of his theorem and the algorithm.
- **Error bounds for leverage and exotic prices.** For bounded variance independent of the price noise, reflection on a bounded corridor and a regular reference solution, the leverage rate combines sampling order one half, time order β and spatial order two. The same order controls regular payoffs that vanish on the barrier, as well as Lipschitz path payoffs. The two-thirds power of that rate controls digitals and autocallables under the paper's assumptions.

## Structure of the proof

![Proof dependency diagram linking the implicit step to exact calls, the energy estimate to compactness and existence, and the error estimates to exotic prices.](assets/proof-structure.png)

1. **Solve and calibrate one step.** The implicit resolvent is positive. Its calibration identity makes the difference of two candidate solutions an invariant signed measure for a positive kernel. The prescribed marginal then forces the difference to vanish. With correlated noise, an increasing transport restores the target after the factor innovation is revealed.
2. **Control the conditional variance as the mesh shrinks.** Group variance values into classes and compare their weighted spot distribution functions. The fixed spot marginal yields an energy inequality that controls fluctuations of the conditional variance and gives compactness of the leverage functions.
3. **Identify the limit and determine when it is unique.** The proof passes to the limiting calibration and checks the covariance with the factor noise. A separate uniqueness argument combines Rubtsov's transform estimate with an energy taken along the factor's diffusion fields. That energy accommodates degenerate noise and several factors.
4. **Transfer the leverage error to prices.** In the regular reflected setting, the exact conditional densities serve as the reference in the energy estimate. Stability estimates for payoff expectations then turn leverage errors into price errors.

## Numerical results

![Leverage error against wall-clock time on five synthetic models. Solid lines show this paper's methods and dashed lines show implementations from the literature.](assets/time-to-accuracy.png)

The curves compare wall-clock cost at a common mean relative leverage error. Each setting is checked against three numerical reference profiles. At a 2% tolerance the fast conditional-density method takes **1.014 s** on rough Bergomi with ρ = −0.7, versus 3.951 s for kernel particles. With ρ = −0.9 the kernel reaches the same tolerance in **3.903 s**, versus 6.515 s for the fast conditional-density method. At 3% the latter takes **1.015 s** in that case. These are measurements for the tested configurations on one machine.

On 105 EURO STOXX 50 quotes, the fitted calibration has a **0.308 bp RMS** implied-volatility error against the original observations. The residual on the fitted call grid is at most **1.6 × 10⁻¹⁵** in normalized price units.

- [Synthetic benchmark runs](data/benchmark-runs.csv)
- [Market-data results](data/market-audit.csv)
- [Calibration code](code/exact_calibration.py)
- [Summary script](code/benchmark_summary.py)

## Use of AI

This paper was written with extensive help from AI tools: Claude Opus (Anthropic) and Codex (OpenAI). They assisted with the proofs, the programs and the text. The author directed the work and is responsible for its content. The author has checked and understood some parts of the paper, but not all of them. The paper has not been peer reviewed, and corrections are welcome as issues in this repository.

## Citation

```bibtex
@misc{portier2026constructive,
  title  = {Constructive Existence of Calibrated Local-Stochastic Volatility Models},
  author = {Portier, Adrien},
  year   = {2026},
  note   = {Preprint, Hexagon 2612.13526v1},
  doi    = {10.5281/zenodo.25846192},
  url    = {https://hexagonmath.org/2612.13526v1}
}
```

## License

The paper is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code under the [Apache License 2.0](LICENSE). The market quotes come from QuantLib and keep [their own license](data/QUANTLIB-LICENSE.txt).
