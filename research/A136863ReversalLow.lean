import A136863Gap

namespace A136863

/-- Carry from the low i places of 2x-1 into the next column, for x=1+w ending in 1. -/
private def carry (x i : Nat) := (2 * (x % 10^i) - 1) / 10^i

private theorem carry_lt_two (x i : Nat) : carry x i < 2 := by
  have h := Nat.mod_lt x (Nat.pow_pos (n := i) (by decide : (0:Nat)<10))
  exact (Nat.div_lt_iff_lt_mul (Nat.pow_pos (by decide))).2 (by omega)

private theorem next_carry_zero {x i : Nat} (hd : digit x i = 0) :
    carry x (i+1) = 0 := by
  have hr := Nat.mod_lt x (Nat.pow_pos (n := i) (by decide : (0:Nat)<10))
  unfold digit at hd
  unfold carry
  rw [Nat.pow_succ, Nat.mod_mul, hd]
  simp only [Nat.mul_zero, Nat.add_zero]
  apply Nat.div_eq_of_lt; omega

private theorem next_carry_one {x i : Nat} (hd : digit x i = 7) :
    carry x (i+1) = 1 := by
  have hr := Nat.mod_lt x (Nat.pow_pos (n := i) (by decide : (0:Nat)<10))
  unfold digit at hd
  unfold carry
  rw [Nat.pow_succ, Nat.mod_mul, hd]
  apply Nat.div_eq_of_lt_le <;> omega

/-- Exact column formula for 0 < i <= 2a, including the contribution from 10^(2a) w. -/
private theorem column {x a i w : Nat} (hu : x%10=1) (hi : 0<i) (hle : i≤2*a)
    (h : x^2 + 1 = 10^(2*a)*w + 2*x) :
    digit (x^2) i = (10^(2*a-i)*w + 2*digit x i + carry x i)%10 := by
  let r := 10^i
  let q := x/r
  let b := x%r
  have hr : 0<r := Nat.pow_pos (by decide)
  have h10 : (10:Nat) ∣ r := Nat.pow_dvd_pow 10 (show 1≤i by omega)
  have hb : 0<b := by
    have hmod := Nat.mod_mod_of_dvd x h10
    change b%10=x%10 at hmod
    by_cases hz : b=0
    · simp [hz,hu] at hmod
    · omega
  have hsplit : b+r*q=x := Nat.mod_add_div x r
  have hpow : 10^(2*a) = r*10^(2*a-i) := by
    change 10^(2*a) = 10^i*10^(2*a-i)
    rw [← Nat.pow_add]; congr 1; omega
  have gen : r*(10^(2*a-i)*w + 2*q) + 2*b = 10^(2*a)*w + 2*x := by
    rw [hpow, ← hsplit]; grind
  have rep : x^2 = r*(10^(2*a-i)*w + 2*q) + (2*b-1) := by omega
  change x^2/r%10 = (10^(2*a-i)*w+2*(q%10)+(2*b-1)/r)%10
  rw [rep, Nat.mul_add_div hr]
  omega

private theorem low_options {d c : Nat} (hd : Allowed d) (hc : c<2)
    (hs : Allowed ((2*d+c)%10)) : (d=0 ∨ d=7) ∧ (d=7 → c=0) := by
  unfold Allowed at *; omega

/-- Low-digit constraints for the reversal proof, with the first positive nonzero position a and four possible cases. -/
theorem reversal_low {x a : Nat} (ha : 2≤a) (hunits : x%10^a=1)
    (hna : digit x a ≠ 0) (had : Admissible x) (hsq : Admissible (x^2)) :
    digit x a = 7 ∧ digit x (a+1)=0 ∧
    (digit x (2*a-1)=7 → digit x (2*a-2)=0) ∧
    ((digit x (2*a-1)=0 ∧ digit x (2*a)=1) ∨
     (digit x (2*a-1)=0 ∧ digit x (2*a)=4) ∨
     (digit x (2*a-1)=7 ∧ digit x (2*a)=0) ∨
     (digit x (2*a-1)=7 ∧ digit x (2*a)=7)) := by
  let u := x/10^a
  have hx : x = 10^a*u+1 := by
    have h := Nat.mod_add_div x (10^a)
    dsimp only [u]; omega
  have hu : x%10=1 := by
    have hv := Nat.mod_mod_of_dvd x (Nat.pow_dvd_pow 10 (show 1≤a by omega))
    simpa [hunits] using hv.symm
  have hK : 10^(2*a) = 10^a*10^a := by
    rw [← Nat.pow_add]; congr 1; omega
  have hexp : x^2+1 = 10^(2*a)*u^2 + 2*x := by rw [hx,hK]; grind
  have low (i : Nat) (hi : 0<i) (hi' : i<2*a) :
      (digit x i=0 ∨ digit x i=7) ∧ (digit x i=7 → carry x i=0) := by
    have h := column hu hi (by omega : i≤2*a) hexp
    have hp : 10^(2*a-i) = 10*10^(2*a-i-1) := by
      calc
        10^(2*a-i) = 10^((2*a-i-1)+1) := by congr 1; omega
        _ = _ := by rw [Nat.pow_succ,Nat.mul_comm]
    rw [hp, Nat.mul_assoc 10] at h
    have hs := hsq i
    rw [h] at hs
    have hsame : (10*(10^(2*a-i-1)*u^2) + 2*digit x i + carry x i)%10 =
        (2*digit x i + carry x i)%10 := by omega
    rw [hsame] at hs
    exact low_options (had i) (carry_lt_two x i) hs
  have ha7 : digit x a=7 := (low a (by omega) (by omega)).1.resolve_left hna
  have sep (j : Nat) (hj : 0<j) (hj' : j+1<2*a)
      (hd : digit x j=7) : digit x (j+1)=0 := by
    have c := next_carry_one hd
    have h := low (j+1) (by omega) hj'
    rcases h.1 with hz|h7
    · exact hz
    · have := h.2 h7; omega
  have prev (he : digit x (2*a-1)=7) : digit x (2*a-2)=0 := by
    rcases (low (2*a-2) (by omega) (by omega)).1 with hz|hz
    · exact hz
    · have hn := sep (2*a-2) (by omega) (by omega) hz
      rw [show 2*a-2+1=2*a-1 by omega] at hn; omega
  refine ⟨ha7, sep a (by omega) (by omega) ha7, prev, ?_⟩
  have he := (low (2*a-1) (by omega) (by omega)).1
  have hc := column hu (by omega : 0<2*a) (Nat.le_refl _) hexp
  simp only [Nat.sub_self, Nat.pow_zero, Nat.one_mul] at hc
  have usq : u^2%10=9 := by
    change u%10=7 at ha7
    rw [Nat.pow_two, Nat.mul_mod, ha7]
  have hg := hsq (2*a)
  rw [hc] at hg
  have hd := had (2*a)
  have ei : 2*a-1+1=2*a := by omega
  rcases he with hz|hz
  · have cc := next_carry_zero hz
    rw [ei] at cc
    unfold Allowed at hg hd
    omega
  · have cc := next_carry_one hz
    rw [ei] at cc
    unfold Allowed at hg hd
    omega

end A136863