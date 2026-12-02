import Std

namespace A136863

/-- Decimal digit at position i, with the units at position zero. -/
def digit (x i : Nat) := x / 10 ^ i % 10

def Allowed (d : Nat) : Prop := d = 0 ∨ d = 1 ∨ d = 4 ∨ d = 7

def Admissible (x : Nat) : Prop := ∀ i, Allowed (digit x i)

private theorem digit_next (x i : Nat) :
    digit x (i+1) = x / 10^i / 10 % 10 := by
  simp only [digit, Nat.pow_succ, Nat.div_div_eq_div_mul]

/-- If three specified input digits are zero, the two-digit square block starting
at position 2a equals 49 plus twice the input digit at 2a. -/
theorem square_block {x a : Nat} (ha : 0 < a) (hunits : x % 10^a = 1)
    (hna : digit x a ≠ 0) (had : Allowed (digit x a))
    (has : Allowed (digit (x^2) a))
    (hnext : digit x (a+1) = 0) (hlow : digit x (2*a-1) = 0)
    (hhigh : digit x (2*a+1) = 0) :
    (x^2 / 10^(2*a)) % 100 = 49 + 2 * digit x (2*a) := by
  let R := 10^a
  let K := 10^(2*a)
  let T := 10^(2*a-1)
  let u := x/R
  let q := x/K
  let b := x%K
  have hR : 10 ≤ R := Nat.pow_le_pow_right (by decide : 0 < (10:Nat)) (show 1 ≤ a by omega)
  have hK : 0 < K := Nat.pow_pos (by decide)
  have hT : 0 < T := Nat.pow_pos (by decide)
  have hR10 : R = 10 * 10^(a-1) := by
    change 10^a = _
    calc
      10^a = 10^((a-1)+1) := by congr 1; omega
      _ = _ := by rw [Nat.pow_succ, Nat.mul_comm]
  have hKT : K = T*10 := by
    change 10^(2*a) = 10^(2*a-1)*10
    rw [← Nat.pow_succ]; congr 1; omega
  have hKR : K = R*R := by
    change 10^(2*a) = 10^a * 10^a
    rw [← Nat.pow_add]; congr 1; omega
  have hx : x = R*u+1 := by
    have h := Nat.mod_add_div x R
    change x % R = 1 at hunits
    dsimp only [u]; omega
  have hsqa : x^2 = R*(R*(u*u)+2*u)+1 := by rw [hx]; grind
  have small : 1/R = 0 := Nat.div_eq_of_lt (by omega)
  have hfirst : digit (x^2) a = (2*u)%10 := by
    change x^2 / R % 10 = _
    rw [hsqa, Nat.mul_add_div (by omega : 0<R), small, Nat.add_zero, hR10]
    have h : 10 * 10^(a-1) * (u*u) + 2*u = 2*u + 10*(10^(a-1)*(u*u)) := by grind
    rw [h, Nat.add_mul_mod_self_left]
  change Allowed (u%10) at had
  change u%10 ≠ 0 at hna
  rw [hfirst] at has
  have hu7 : u%10=7 := by unfold Allowed at *; omega
  rw [digit_next] at hnext
  change u/10%10=0 at hnext
  have hu100 : u%100=7 := by omega
  have huSq : u^2 % 100 = 49 := by rw [Nat.pow_two, Nat.mul_mod, hu100]
  have hxq : b + K*q = x := Nat.mod_add_div x K
  have hbpos : 0 < b := by
    have ht := Nat.mod_mod_of_dvd x (Nat.pow_dvd_pow 10 (show a ≤ 2*a by omega))
    change b%R=x%R at ht
    change x%R=1 at hunits
    by_cases hb : b=0
    · simp [hb,hunits] at ht
    · omega
  have hbsmall : b < T := by
    change x / T % 10 = 0 at hlow
    change x % K < T
    rw [hKT, Nat.mod_mul, hlow, Nat.mul_zero, Nat.add_zero]
    exact Nat.mod_lt _ hT
  have hrem : 2*b-1 < K := by omega
  have eq₁ : x^2 + 1 = K*u^2 + 2*x := by rw [hx,hKR]; grind
  have eq₂ : K*(u^2+2*q) + 2*b = K*u^2 + 2*x := by rw [←hxq]; grind
  have rep : x^2 = K*(u^2+2*q) + (2*b-1) := by omega
  have hdiv : x^2/K = u^2 + 2*q := by
    rw [rep, Nat.mul_add_div hK, Nat.div_eq_of_lt hrem, Nat.add_zero]
  rw [digit_next] at hhigh
  change q/10%10=0 at hhigh
  have hq : q%100=q%10 := by omega
  change x^2/K%100=49+2*(q%10)
  rw [hdiv, Nat.add_mod, huSq, Nat.mul_mod 2 q 100, hq]
  omega

/-- If the first nonzero input digit above the units is at a and square digit a is allowed,
zeros at three specified input positions force a forbidden square digit at 2a or 2a+1. -/
theorem forbidden_square_digit {x a : Nat} (ha : 0 < a)
    (hunits : x % 10^a = 1) (hna : digit x a ≠ 0)
    (had : Admissible x) (hsqA : Allowed (digit (x^2) a))
    (hnext : digit x (a+1) = 0) (hlow : digit x (2*a-1) = 0)
    (hhigh : digit x (2*a+1) = 0) :
    ¬ Allowed (digit (x^2) (2*a)) ∨ ¬ Allowed (digit (x^2) (2*a+1)) := by
  have h := square_block ha hunits hna (had a) hsqA hnext hlow hhigh
  have hd := had (2*a)
  rw [digit_next]
  unfold Allowed digit at *
  omega

/-- If x and its square have only allowed digits, one of these three input digits is nonzero. -/
theorem three_positions {x a : Nat} (ha : 0 < a)
    (hunits : x % 10^a = 1) (hna : digit x a ≠ 0)
    (had : Admissible x) (hsq : Admissible (x^2)) :
    digit x (a+1) ≠ 0 ∨ digit x (2*a-1) ≠ 0 ∨ digit x (2*a+1) ≠ 0 := by
  by_cases h₁ : digit x (a+1)=0
  · by_cases h₂ : digit x (2*a-1)=0
    · right; right; intro h₃
      exact (forbidden_square_digit ha hunits hna had (hsq a) h₁ h₂ h₃).elim
        (fun h => h (hsq _)) (fun h => h (hsq _))
    · exact Or.inr (Or.inl h₂)
  · exact Or.inl h₁

end A136863