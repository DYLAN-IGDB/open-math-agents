import A136863Gap

namespace A136863

/-- 两个有 h+1 位的正整数，彼此的十进制数位按相反次序排列。 -/
structure DecimalReversal (x y h : Nat) : Prop where
  xLower : 10^h ≤ x
  xUpper : x < 10^(h+1)
  yLower : 10^h ≤ y
  yUpper : y < 10^(h+1)
  mirror : ∀ i, i ≤ h → digit y (h-i) = digit x i

private theorem digit_add_power {m i k : Nat} (hi : i<k) :
    digit (10^k+m) i = digit m i := by
  have hp : 10^k = 10^i * (10*10^(k-i-1)) := by
    calc
      10^k = 10^(i+(1+(k-i-1))) := by congr 1; omega
      _ = _ := by rw [Nat.pow_add, Nat.pow_add, Nat.pow_one]
  unfold digit
  rw [hp, Nat.mul_add_div (Nat.pow_pos (by decide))]
  omega

/-- 去掉最高位的一单位后，按指定的十次幂放大和截断，剩余的第 i 位
等于反转前输入的第 2a-i 位。这里用的都是自然数整除和实际十进制位。 -/
theorem reversal_window_digit {x y h a i : Nat} (rev : DecimalReversal x y h)
    (ha : 2*a ≤ h) (hi : i < 2*a) :
    digit (10^a*(y-10^h)/10^(h-a)) i = digit x (2*a-i) := by
  let s := h-2*a
  let t := y-10^h
  let m := 10^a*t/10^(h-a)
  have hB : 10^(h-a) = 10^a*10^s := by
    rw [← Nat.pow_add]; dsimp only [s]; congr 1; omega
  have hR : m = t/10^s := by
    unfold m; rw [hB, Nat.mul_div_mul_left _ _ (Nat.pow_pos (by decide))]
  have hh : 10^h = 10^s * 10^(2*a) := by
    rw [← Nat.pow_add]; dsimp only [s]; congr 1; omega
  have hy : y = 10^s*10^(2*a)+t := by
    rw [← hh]; exact (Nat.add_sub_of_le rev.yLower).symm
  have hp : y/10^s = 10^(2*a)+m := by
    calc
      y/10^s = (10^s*10^(2*a)+t)/10^s := congrArg (· /10^s) hy
      _ = _ := by rw [Nat.mul_add_div (Nat.pow_pos (by decide)), hR]
  have hd : digit y (s+i) = digit (y/10^s) i := by
    simp only [digit, Nat.pow_add, Nat.div_div_eq_div_mul]
  have hj : h-(2*a-i)=s+i := by dsimp only [s]; omega
  have hr := rev.mirror (2*a-i) (by omega)
  rw [hj, hd, hp, digit_add_power hi] at hr
  exact hr

/-- 反转低端信息决定高端截断整数的末两位；若再前一位是零，
同一数值也就是其末三位。条件 2≤a 保证这三位都落在截取窗口内。 -/
theorem reversal_blocks {x y h a : Nat} (rev : DecimalReversal x y h)
    (ha : 2 ≤ a) (hlen : 2*a ≤ h) :
    let m := 10^a*(y-10^h)/10^(h-a)
    m%100 = 10*digit x (2*a-1)+digit x (2*a) ∧
    (digit x (2*a-2)=0 → m%1000 = 10*digit x (2*a-1)+digit x (2*a)) := by
  let m := 10^a*(y-10^h)/10^(h-a)
  have h0 := reversal_window_digit rev hlen (by omega : 0 < 2*a)
  have h1 := reversal_window_digit rev hlen (by omega : 1 < 2*a)
  have h2 := reversal_window_digit rev hlen (by omega : 2 < 2*a)
  change m/1%10 = digit x (2*a-0) at h0
  change m/10%10 = digit x (2*a-1) at h1
  change m/100%10 = digit x (2*a-2) at h2
  simp only [Nat.div_one, Nat.sub_zero] at h0
  have hTwo : m%100 = 10*digit x (2*a-1)+digit x (2*a) := by
    rw [show 100 = 10*10 by decide, Nat.mod_mul, h0, h1, Nat.add_comm]
  refine ⟨hTwo, ?_⟩
  intro hz
  change m%1000=_
  rw [show 1000=100*10 by decide, Nat.mod_mul, h2, hz, Nat.mul_zero, Nat.add_zero, hTwo]

end A136863