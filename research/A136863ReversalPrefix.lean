import A136863Gap

namespace A136863

private theorem append_digit (y k : Nat) :
    y / 10^k = 10 * (y / 10^(k+1)) + digit y k := by
  have ht := Nat.mod_add_div (y / 10^k) 10
  rw [Nat.pow_succ, ← Nat.div_div_eq_div_mul]
  unfold digit
  omega

/-- Read from the leading end: a 1, then a-1 zeros, a 7, and a zero. -/
theorem reversal_prefix {y h a : Nat} (ha : 2 ≤ a) (hh : 2*a ≤ h)
    (hlen : y < 10^(h+1)) (htop : digit y h = 1)
    (hzero : ∀ i, 0 < i → i < a → digit y (h-i) = 0)
    (hseven : digit y (h-a) = 7) (hnext : digit y (h-(a+1)) = 0) :
    y / 10^(h-a-1) = 10^(a+1) + 70 := by
  have hbound : y / 10^h < 10 := by
    apply (Nat.div_lt_iff_lt_mul (Nat.pow_pos (by decide))).2
    simpa [Nat.pow_succ, Nat.mul_comm] using hlen
  have hfirst : y / 10^h = 1 := by
    unfold digit at htop
    rwa [Nat.mod_eq_of_lt hbound] at htop
  have hprefix (i : Nat) : i < a → y / 10^(h-i) = 10^i := by
    induction i with
    | zero =>
      intro _
      simpa using hfirst
    | succ i ih =>
      intro hi
      have hp := ih (by omega)
      have hs := append_digit y (h-(i+1))
      rw [show h-(i+1)+1 = h-i by omega, hp,
        hzero (i+1) (by omega) hi] at hs
      simpa [Nat.pow_succ, Nat.mul_comm] using hs
  have hs := append_digit y (h-a)
  rw [show h-a+1 = h-(a-1) by omega, hprefix (a-1) (by omega), hseven] at hs
  have hp : 10 * 10^(a-1) = (10:Nat)^a := by
    rw [Nat.mul_comm, ← Nat.pow_succ]
    congr 1
    omega
  rw [hp] at hs
  have ht := append_digit y (h-(a+1))
  rw [show h-(a+1)+1 = h-a by omega, hs, hnext] at ht
  rw [show h-a-1 = h-(a+1) by omega, ht, Nat.pow_succ]
  omega

end A136863
