# 数学研究与可复算证书 · Mathematical results and certificates

Published by [DYLAN-IGDB](https://github.com/DYLAN-IGDB) with OpenAI Codex assistance. The notes identify the mathematicians who posed the questions and cite the results they use. Priority of publication has not been established.

## Answers to published questions

| Question | Answer and independently checkable evidence |
|---|---|
| [McCormack–Zelinsky, Q39](https://arxiv.org/html/2312.11661v4#Thmtheorem39) | \(163920\) admits a complement-closed set of divisors summing to \(2n\), but none containing \(1,n\). [Proof](./McCormack-Zelinsky-Q39.md) |
| [McCormack–Zelinsky, Q42](https://arxiv.org/html/2312.11661v4#Thmtheorem42) | \(174592\) is both near-perfect and strongly pseudoperfect. The excess divisor sum is \(43648=n/4\), also the sum of seven complementary pairs. [Proof with all seven pairs](./McCormack-Zelinsky-Q42.md) |
| [McCormack–Zelinsky, conjectures 46 and 47](https://arxiv.org/html/2312.11661v4#Thmtheorem46) | \(47058\) is both primary pseudoperfect and strongly pseudoperfect. Its eight retained complementary pairs sum to \(94116\). [Counterexample](./McCormack-Zelinsky-Q46-Q47-Giuga.md) |
| [The same authors’ assertion about strongly pseudoperfect Giuga numbers, immediately after conjecture 47](https://arxiv.org/html/2312.11661v4#Thmtheorem47) | \(66198\) has both properties. The eight retained pairs sum to \(132396\). This concerns an intersection of two classes of integers. [Counterexample and prime-factor identities](./McCormack-Zelinsky-Q46-Q47-Giuga.md) |
| [Myerson, question 3 on semimagic squares](https://mathoverflow.net/a/499014) | Every \(n\)-by-\(n\) semimagic square over \(\mathbb F_3\) is a sum of at most \(\lceil 3n/2\rceil\) signed permutation matrices. [Proof for arbitrary \(n\)](./Myerson-F3-semimagic.md) |

From this directory, run the following with Python 3 and its standard library.

~~~sh
python mccormack_zelinsky_examples.py
python strong_pseudoperfect_check.py
python myerson_f3_check.py
~~~

## A136863 and other open questions

[Robert Israel’s conjecture](https://oeis.org/A136863) asks whether \(1\) and \(1071\) are the only integers with nonzero final digit for which the integer and its square both use only \(0,1,4,7\). The general case remains open here. The notes prove restrictions on actual carries without assuming a common prefix and suffix, and classify several infinite families.

- [Reconstruction of a middle block and classification with at most two 1s and any number of 7s](./A136863-two-ones.md)
- [High and low square digits forced by a long repeated middle word](./A136863-opposite-periods.md)
- [Independent repetitions and four-digit carry constraints](./A136863-periodic-seams.md)
- [The high prefix 1071 and the periodic word 470](./A136863-periodic-contact.md)
- [All positive integer powers of strongly pseudoperfect numbers, partial results](./StrongPowersMiddle.md)
- [Exact covers of an interval, each congruence class hitting at least three points](./MPS-reflection.md)

中文总索引列出完整答案、已证特例和各题的一般情形。[研究记录](./research-status.md)
