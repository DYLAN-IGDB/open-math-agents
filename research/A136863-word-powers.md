# A decimal word power cannot be a positive solution

Call an integer admissible if it and its square use only $D=\{0,1,4,7\}$. Repeating a nonzero word at least twice never gives an admissible integer, even with leading or trailing zeros in the word. We prove more: if an admissible positive integer $x$ ends in a nonzero digit and is written in $n\ge2p$ places (initial zeros allowed), its first $p$ digits cannot be $W$ while its final $2p$ digits are $WW$. The specified positions may overlap. [OEIS A136863](https://oeis.org/A136863)

Let $B=10^p$ and let $w$ be the value of $W$. The units digit must be 1 since 4 and 7 square to final digits 6 and 9. Write $w^2=BH+L$, $0\le L<B$. Since $x\equiv(1+B)w\bmod B^2$, the lowest blocks of its square are $L$ and $T=(H+2L)\bmod B$. Both have admissible digits, $L\le7(B-1)/9$, and $L$ ends in 1.

At the other end $z=x/10^{n-p}=w+e$ with $0\le e\le7/9$ and $w\le7(B-1)/9$. Thus
$$
 0\le z^2/B-H=(L+2we+e^2)/B
 \le(161B-112)/(81B)<2.
$$
Hence $G=\lfloor z^2/B\rfloor=\lfloor x^2/10^{2n-p}\rfloor$ is either $H$ or $H+1$ and has admissible digits. If $G=H$, the units of $G$ and $T$ differ by 2 modulo 10, impossible. If $G=H+1$, the units of $T$ exceed those of $G$ by 1 modulo 10. The only such ordered pair in $D$ is $(0,1)$, so $G$ ends in 0.

For $w=1$ one gets $T=2$, a contradiction. Otherwise let $a$ be the lowest nonzero digit above the units in $w$. Its digit $d$ gives $L\equiv1+2d\,10^a\bmod 10^{a+1}$. Admissibility forces $d=7$ and digit 4 at position $a$ of $L$. We obtain $T\equiv G+1+8\,10^a\bmod 10^{a+1}$. Adding 1 to $G$ causes no carry. Adding 8 at position $a$ changes its digit to one of $8,9,2,5$, all forbidden.

Finally, if $w=10^j u$ with $u$ ending in a nonzero digit, $t$ repetitions have value $10^ju(1+B+\cdots+B^{t-1})$. Removing those trailing zeros leaves the $p$-digit zero-padded word for $u$ repeated $t$ times. For $t\ge2$ the prefix and suffix contradiction applies. Repetition of an all-zero word gives the admissible value 0.
