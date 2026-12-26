# The Hilbert depth profile of a family of squarefree monomial quotients

[Paper](Profile.pdf) · [LaTeX](Profile.tex) · [Lean certificates](Certificate.lean) · [Independent exact checks](check.py)

Research draft for independent review, 27 December 2026.

[Bordianu and Cimpoeaş, Conjecture 3.4 and Remark 3.5](https://arxiv.org/pdf/2607.11691#page=16) concern the ideals

$$ I_{n,r} = x_1\cdots x_{r-1}(x_r,\ldots,x_{n+r-1}) \subset S=K[x_1,\ldots,x_{n+r-1}]. $$

## Main results

For every integer $n\ge2$, the Hilbert depth of the quotient $S/I_{n,n}$ is one of the two integers

$$ \lfloor \alpha n\rfloor-2,\qquad \lfloor \alpha n\rfloor-1. $$

Here $\alpha=1.817007037584595\ldots$ is transcendental. With $\delta=2-\alpha$, it is determined by

$$ \max_{0<u<1} u(1+u)^{1-\delta}(1-u)^\delta = 1. $$

The smaller value occurs with natural density about 77.56%, and the larger with density about 22.44%. The paper also determines the limiting Hilbert depth for every proportional growth rate of $n$ and $r$. The profile decreases strictly and is analytic in the interior. Its logarithmic asymptotic at the left endpoint rules out an analytic extension there.

## Verification

Use Python 3.10 or later, elan and the pinned Lean 4.36.0 toolchain. Only the standard libraries are needed.

```sh
python verify.py
```

The verifier builds the Lean project and checks that all eleven integer certificates are axiom-free. The endpoint certificate verifies the rational comparisons used to enclose the slope. Ten blocks check the two finite binomial tests and matching ceilings at every order from 2 through 99. Lean uses kernel reduction throughout. Python independently verifies the bounds by rational arithmetic and checks the estimates on the rectangle used for the infinite range.

The commutative algebra, reduction to the integer tests, analytic estimates and limiting arguments are written proofs. The formalization covers the finite calculations in Section 7. To typeset the paper, run `tectonic Profile.tex`.

OpenAI ChatGPT/Codex assisted with the research, code and writing. This draft has not been peer reviewed. No claim of priority is made.
