import Std

namespace A136863ReversalHigh

def Allowed (d : Nat) : Prop := d = 0 ∨ d = 1 ∨ d = 4 ∨ d = 7
def digit (x i : Nat) : Nat := x / 10^i % 10

private theorem error_bounds {B T r : Nat} (hB : 0 < B)
    (hlo : 7*B ≤ T) (hhi : 90*T ≤ 637*B) (hrem : 9*r ≤ 7*B) :
    49 ≤ (T*T+2*B*r)/(B*B) ∧ (T*T+2*B*r)/(B*B) < 52 := by
  have hBB : 0 < B*B := Nat.mul_pos hB hB
  constructor
  · apply (Nat.le_div_iff_mul_le hBB).2
    calc
      49*(B*B) = (7*B)*(7*B) := by grind
      _ ≤ T*T := Nat.mul_le_mul hlo hlo
      _ ≤ _ := by omega
  · apply (Nat.div_lt_iff_lt_mul hBB).2
    have hs := Nat.mul_le_mul hhi hhi
    have hr := Nat.mul_le_mul_left (1800*B) hrem
    have hs' : 8100*(T*T) ≤ 405769*(B*B) := by grind
    have hr' : 16200*(B*r) ≤ 12600*(B*B) := by grind
    have h : 8100*(T*T+2*B*r) < 8100*(52*(B*B)) := by grind
    omega

/-- Extract the two-place rounding error from the square after division.
The quotient M and remainder r are from the ordinary division of A*T by B. -/
theorem square_high_block {A B T : Nat} (hB : 0 < B)
    (hlo : 7*B ≤ T) (hhi : 90*T ≤ 637*B) (hrem : 9*(A*T%B) ≤ 7*B) :
    ∃ K, 49 ≤ K ∧ K < 52 ∧
      ((A*B+T)^2)/(B*B) = A*A + 2*(A*T/B) + K := by
  let M := A*T/B
  let r := A*T%B
  have hdiv : r + B*M = A*T := Nat.mod_add_div _ _
  have he : (A*B+T)^2 = B*B*(A*A+2*M) + (T*T+2*B*r) := by
    have h := congrArg (fun u : Nat => 2*B*u) hdiv
    grind
  have ⟨h₁,h₂⟩ := error_bounds hB hlo hhi hrem
  refine ⟨(T*T+2*B*r)/(B*B),h₁,h₂,?_⟩
  rw [he, Nat.mul_add_div (Nat.mul_pos hB hB)]

private theorem suffix_table {H M K : Nat} (hH : H%1000=0)
    (h₁ : 49 ≤ K) (h₂ : K < 52)
    (hM : M%100=1 ∨ M%100=4 ∨ M%100=70 ∨ M%1000=77) :
    ¬ Allowed ((H+2*M+K)/10%10) ∨ ¬ Allowed ((H+2*M+K)/100%10) := by
  unfold Allowed
  rcases hM with h | h | h | h <;> omega

private theorem square_power_mod {a : Nat} (ha : 2 ≤ a) : (10^a*10^a)%1000=0 := by
  have hx : 2*a = (2*a-3)+3 := by omega
  have he : 10^a*10^a = 10^(2*a) := by rw [← Nat.pow_add]; congr 1; omega
  rw [he, hx, Nat.pow_add, Nat.mul_mod]
  simp

/-- The supplied four suffixes of M each force an actual forbidden digit of y².
The input y is presented as its leading power of ten plus the tail T. -/
theorem forbidden_high_digit {a b T : Nat} (ha : 2 ≤ a)
    (hlo : 7*10^b ≤ T) (hhi : 90*T ≤ 637*10^b)
    (hrem : 9*((10^a*T)%10^b) ≤ 7*10^b)
    (hM : (10^a*T/10^b)%100=1 ∨ (10^a*T/10^b)%100=4 ∨
          (10^a*T/10^b)%100=70 ∨ (10^a*T/10^b)%1000=77) :
    ¬ Allowed (digit ((10^a*10^b+T)^2) (2*b+1)) ∨
    ¬ Allowed (digit ((10^a*10^b+T)^2) (2*b+2)) := by
  have ⟨K,h₁,h₂,hq⟩ := square_high_block (Nat.pow_pos (by decide)) hlo hhi hrem
  have hA := square_power_mod ha
  have ht := suffix_table hA h₁ h₂ hM
  have hpow : 10^(2*b)=10^b*10^b := by rw [← Nat.pow_add]; congr 1; omega
  rw [← hq, ← hpow] at ht
  simpa only [digit, Nat.pow_add, Nat.div_div_eq_div_mul,
    show 10^1=(10:Nat) by decide, show 10^2=(100:Nat) by decide] using ht

def Admissible (y : Nat) : Prop := ∀ i, Allowed (digit y i)

/-- Any finite tail consisting of allowed digits occupies at most 7/9
of the interval between two adjacent prefixes. -/
theorem remainder_bound {y : Nat} (hy : Admissible y) (b : Nat) :
    9*(y%10^b) ≤ 7*10^b := by
  induction b with
  | zero => simp [Nat.mod_one]
  | succ i ih =>
    have hd := hy i
    unfold Allowed digit at hd
    have hd7 : y/10^i%10 ≤ 7 := by omega
    have hm := Nat.mul_le_mul_left (10^i) hd7
    rw [Nat.pow_succ, Nat.mod_mul]
    grind

theorem shifted_remainder_bound {y : Nat} (hy : Admissible y) (a b : Nat) :
    9*((10^a*y)%10^b) ≤ 7*10^b := by
  by_cases hab : a ≤ b
  · have hB : 10^b = 10^a*10^(b-a) := by
      rw [← Nat.pow_add]; congr 1; omega
    rw [hB, Nat.mul_mod_mul_left]
    have hm := Nat.mul_le_mul_left (10^a) (remainder_bound hy (b-a))
    grind
  · have hd := Nat.dvd_trans (Nat.pow_dvd_pow 10 (show b ≤ a by omega))
        (Nat.dvd_mul_right (10^a) y)
    rw [Nat.mod_eq_zero_of_dvd hd]
    omega

/-- The decimal prefix ending in 70 yields both estimates on the upper tail;
the unrestricted remainder estimate applies after multiplying the tail by 10^a. -/
theorem prefix_estimates {y a b : Nat} (hb : 1 ≤ b) (hy : Admissible y)
    (hprefix : y/10^(b-1)=10^(a+1)+70) :
    let T := y-10^a*10^b
    y=10^a*10^b+T ∧ 7*10^b ≤ T ∧ 90*T ≤ 637*10^b ∧
      9*((10^a*T)%10^b) ≤ 7*10^b := by
  let R := y%10^(b-1)
  have hB : 10^b = 10^(b-1)*10 := by
    rw [← Nat.pow_succ]; congr 1; omega
  have hpos := Nat.mod_add_div y (10^(b-1))
  rw [hprefix, Nat.pow_succ] at hpos
  have he : y=10^a*10^b+7*10^b+R := by
    rw [hB]; dsimp only [R]; grind
  have hR := remainder_bound hy (b-1)
  have ht : y-10^a*10^b = 7*10^b+R := by omega
  dsimp only
  refine ⟨by omega, by omega, ?_, ?_⟩
  · rw [ht,hB]
    dsimp only [R]
    omega
  · have hmod : (10^a*(y-10^a*10^b))%10^b = (10^a*y)%10^b := by
      have heq : (10^a*y) = 10^a*(y-10^a*10^b) + 10^b*(10^a*10^a) := by
        rw [ht,he]; grind
      rw [heq, Nat.add_mul_mod_self_left]
    rw [hmod]
    exact shifted_remainder_bound hy a b

/-- All hypotheses and the conclusion concern the original decimal integer y.
The index b-a is the low end of the reversed block. -/
theorem forbidden_from_prefix {y a b : Nat} (ha : 2 ≤ a) (hab : a ≤ b)
    (hy : Admissible y) (hprefix : y/10^(b-1)=10^(a+1)+70)
    (hM : (y/10^(b-a))%100=1 ∨ (y/10^(b-a))%100=4 ∨
          (y/10^(b-a))%100=70 ∨ (y/10^(b-a))%1000=77) :
    ¬ Allowed (digit (y^2) (2*b+1)) ∨ ¬ Allowed (digit (y^2) (2*b+2)) := by
  let T := y-10^a*10^b
  obtain ⟨he,hlo,hhi,hrem⟩ := prefix_estimates (by omega : 1 ≤ b) hy hprefix
  change y=10^a*10^b+T at he
  have hB : 10^b = 10^a*10^(b-a) := by
    rw [← Nat.pow_add]; congr 1; omega
  have hq : 10^a*y/10^b = y/10^(b-a) := by
    rw [hB, Nat.mul_div_mul_left _ _ (Nat.pow_pos (by decide))]
  have hnum : 10^a*y = 10^a*T + 10^b*(10^a*10^a) := by
    calc
      10^a*y = 10^a*(10^a*10^b+T) := congrArg (10^a*·) he
      _ = _ := by grind
  rw [hnum, Nat.add_mul_div_left _ _ (Nat.pow_pos (by decide))] at hq
  have hA := square_power_mod ha
  have hM' : (10^a*T/10^b)%100=1 ∨ (10^a*T/10^b)%100=4 ∨
          (10^a*T/10^b)%100=70 ∨ (10^a*T/10^b)%1000=77 := by omega
  have hf := forbidden_high_digit ha hlo hhi hrem hM'
  rw [← he] at hf
  exact hf

end A136863ReversalHigh
