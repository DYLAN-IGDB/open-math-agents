import A136863ReversalLow
import A136863ReversalHigh
import A136863ReversalDigits
import A136863ReversalPrefix

namespace A136863

private theorem leading_digit {x h : Nat} (hl : 10^h ≤ x) (hu : x < 10^(h+1)) :
    0 < digit x h ∧ x / 10^h = digit x h := by
  have hp : 0 < 10^h := Nat.pow_pos (by decide)
  have h₁ : 1 ≤ x / 10^h := (Nat.le_div_iff_mul_le hp).2 (by simpa)
  have h₂ : x / 10^h < 10 := (Nat.div_lt_iff_lt_mul hp).2 (by
    simpa [Nat.pow_succ, Nat.mul_comm] using hu)
  simp only [digit, Nat.mod_eq_of_lt h₂]
  exact ⟨h₁,True.intro⟩

private theorem above_top {x h j : Nat} (hu : x < 10^(h+1)) (hj : h < j) :
    digit x j = 0 := by
  have hp := Nat.pow_le_pow_right (by decide : 0<(10:Nat)) (show h+1≤j by omega)
  simp [digit, Nat.div_eq_of_lt (Nat.lt_of_lt_of_le hu hp)]

private theorem units_one {x : Nat} (hn : digit x 0 ≠ 0) (hx : Admissible x)
    (hsq : Admissible (x^2)) : digit x 0 = 1 := by
  have hu := hx 0
  have hs := hsq 0
  simp only [digit, Nat.pow_zero, Nat.div_one, Allowed] at *
  rw [Nat.pow_two, Nat.mul_mod] at hs
  rcases hu with e|e|e|e <;> simp_all

private theorem first_digit {x k : Nat} (hu : x % 10 = 1) (hk : x % 10^(k+1) ≠ 1) :
    ∃ a, 0 < a ∧ a ≤ k ∧ x % 10^a = 1 ∧ digit x a ≠ 0 := by
  induction k with
  | zero => simp_all
  | succ k ih =>
    by_cases eq : x % 10^(k+1) = 1
    · refine ⟨k+1, by omega, by omega, eq, ?_⟩
      intro h
      unfold digit at h
      apply hk
      rw [Nat.pow_succ, Nat.mod_mul, h, Nat.mul_zero, Nat.add_zero, eq]
    · obtain ⟨a,h₁,h₂,h₃,h₄⟩ := ih eq
      exact ⟨a,h₁,by omega,h₃,h₄⟩

private theorem zero_before {x a i : Nat} (h : x % 10^a = 1) (hi : 0<i) (hia : i<a) :
    digit x i=0 := by
  have hm := Nat.mod_mod_of_dvd x (Nat.pow_dvd_pow 10 (show i+1≤a by omega))
  have hp := Nat.pow_le_pow_right (by decide : 0<(10:Nat)) (show 1≤i by omega)
  have hpp : 1 < 10^(i+1) := Nat.one_lt_pow (by omega) (by decide)
  rw [h, Nat.mod_eq_of_lt hpp, Nat.pow_succ, Nat.mod_mul] at hm
  by_cases hn : digit x i=0
  · exact hn
  exfalso
  have hh := Nat.mul_le_mul_left (10^i) (show 1 ≤ x/10^i%10 by
    change x/10^i%10 ≠ 0 at hn; omega)
  simp at hh hp
  omega

private theorem tens_seven {x : Nat} (hu : x%10=1) (hn : digit x 1 ≠ 0)
    (hx : Admissible x) (hs : Admissible (x^2)) : digit x 1 = 7 := by
  have dh := hx 1
  have ds := hs 1
  have hm := @Nat.mod_mul 10 10 x
  have hq := @Nat.mod_mul 10 10 (x^2)
  have hm₂ := Nat.mul_mod x x 100
  simp only [digit, Nat.pow_one, Allowed] at *
  change (x*x)%100 = _ at hm₂
  rw [←Nat.pow_two] at hm₂
  rcases dh with e|e|e|e
  · omega
  · have h : x%100=11 := by omega
    rw [h] at hm₂
    omega
  · have h : x%100=41 := by omega
    rw [h] at hm₂
    omega
  · exact e

private theorem starts_seventeen {y h : Nat} (hh : 0<h) (hy : y/10^h=1)
    (hd : digit y (h-1)=7) (hs : Admissible (y^2)) : False := by
  let B := 10^(h-1)
  have hb : 0<B := Nat.pow_pos (by decide)
  have hp : 10^h=B*10 := by
    change 10^h=10^(h-1)*10
    rw [←Nat.pow_succ]; congr 1; omega
  have hdiv : (y/B)/10 = 1 := by rwa [Nat.div_div_eq_div_mul, ←hp]
  change y/B%10=7 at hd
  have h17 : y/B=17 := by omega
  have hlo : 17*B ≤ y := (Nat.le_div_iff_mul_le hb).1 (by omega)
  have hhi : y<18*B := (Nat.div_lt_iff_lt_mul hb).1 (by omega)
  have hs₁ := Nat.mul_le_mul hlo hlo
  have hs₂ := Nat.mul_le_mul (Nat.le_of_lt hhi) (Nat.le_of_lt hhi)
  have hBB := Nat.mul_pos hb hb
  have pw : 10^(2*h)=100*(B*B) := by
    rw [show 2*h=h+h by omega, Nat.pow_add, hp]; grind
  have ha : 2 ≤ y^2/10^(2*h) :=
    (Nat.le_div_iff_mul_le (Nat.pow_pos (by decide))).2 (by rw [pw]; grind)
  have hb' : y^2/10^(2*h) < 4 :=
    (Nat.div_lt_iff_lt_mul (Nat.pow_pos (by decide))).2 (by rw [pw]; grind)
  have hy' := hs (2*h)
  unfold Allowed digit at hy'
  omega

private theorem reversed_allowed {x y h : Nat} (rev : DecimalReversal x y h)
    (hx : Admissible x) : Admissible y := by
  intro j
  by_cases hj : j ≤ h
  · have hm := rev.mirror (h-j) (by omega)
    rw [show h-(h-j)=j by omega] at hm
    rw [hm]; exact hx _
  · rw [above_top rev.yUpper (by omega : h<j)]
    exact Or.inl rfl

/-- If x > 1 and x and its square have only allowed digits, the square of its decimal reversal y has a forbidden digit. -/
theorem reversal_exclusion {x y h : Nat} (rev : DecimalReversal x y h)
    (hn : 1 < x) (hx : Admissible x) (hsx : Admissible (x^2)) :
    ¬ Admissible (y^2) := by
  intro hsy
  have hy := reversed_allowed rev hx
  have xl := leading_digit rev.xLower rev.xUpper
  have yl := leading_digit rev.yLower rev.yUpper
  have m₀ := rev.mirror 0 (Nat.zero_le _)
  have mh := rev.mirror h (Nat.le_refl _)
  simp only [Nat.sub_zero] at m₀
  simp only [Nat.sub_self] at mh
  have x₀ := units_one (x:=x) (by omega) hx hsx
  have y₀ := units_one (x:=y) (by omega) hy hsy
  have xtop : digit x h=1 := by omega
  have ytop : digit y h=1 := by omega
  have ux : x%10=1 := by simpa [digit] using x₀
  have large : x%10^(h+1) ≠ 1 := by rw [Nat.mod_eq_of_lt rev.xUpper]; omega
  obtain ⟨a,ha,ah,root,nonzero⟩ := first_digit ux large
  by_cases eq : a=1
  · subst a
    have hd := rev.mirror 1 ah
    rw [tens_seven ux nonzero hx hsx] at hd
    exact starts_seventeen (by omega) (by omega) hd hsy
  have ha₂ : 2 ≤ a := by omega
  obtain ⟨seven,next,prev,casesED⟩ := reversal_low ha₂ root nonzero hx hsx
  have len : 2*a ≤ h := by
    by_cases hh : 2*a ≤ h
    · exact hh
    exfalso
    have d₀ := above_top rev.xUpper (by omega : h<2*a)
    have d₁ : digit x (2*a-1) ≠ 7 := by
      by_cases same : 2*a-1=h
      · rw [same,xtop]; decide
      · rw [above_top rev.xUpper (by omega : h<2*a-1)]; decide
    rcases casesED with e|e|e|e <;> omega
  have zeros (i : Nat) (hi : 0<i) (hi' : i<a) : digit y (h-i)=0 := by
    rw [rev.mirror i (by omega), zero_before root hi hi']
  have hp := reversal_prefix ha₂ len rev.yUpper ytop zeros
    ((rev.mirror a ah).trans seven) ((rev.mirror (a+1) (by omega)).trans next)
  let b := h-a
  let T := y-10^a*10^b
  have pow : 10^a*10^b=10^h := by
    rw [←Nat.pow_add]; congr 1; dsimp [b]; omega
  obtain ⟨repr,lo,up,rem⟩ := A136863ReversalHigh.prefix_estimates (a:=a) (b:=b)
    (by dsimp [b]; omega) hy hp
  have ⟨two,three⟩ := reversal_blocks rev ha₂ len
  let M := 10^a*T/10^b
  have t₂ : M%100 = 10*digit x (2*a-1)+digit x (2*a) := by
    simpa only [M,T,pow,b] using two
  have t₃ : digit x (2*a-2)=0 → M%1000 = 10*digit x (2*a-1)+digit x (2*a) := by
    simpa only [M,T,pow,b] using three
  have choices : M%100=1 ∨ M%100=4 ∨ M%100=70 ∨ M%1000=77 := by
    rcases casesED with e|e|e|e
    · omega
    · omega
    · omega
    · have := t₃ (prev e.1); omega
  have bad := A136863ReversalHigh.forbidden_high_digit ha₂ lo up rem choices
  change y=10^a*10^b+T at repr
  change ¬ Allowed (digit ((10^a*10^b+T)^2) (2*b+1)) ∨
    ¬ Allowed (digit ((10^a*10^b+T)^2) (2*b+2)) at bad
  rw [←repr] at bad
  exact bad.elim (fun f => f (hsy _)) (fun f => f (hsy _))

/-- A positive decimal palindrome of h+1 digits with admissible input and square equals 1. -/
theorem positive_palindrome {x h : Nat} (pal : DecimalReversal x x h)
    (hx : Admissible x) (hsq : Admissible (x^2)) : x=1 := by
  have hp := Nat.pow_pos (n:=h) (by decide : 0<(10:Nat))
  have hl := pal.xLower
  by_cases hn : 1<x
  · exact (reversal_exclusion pal hn hx hsq hsq).elim
  · omega

/-- Decimal palindrome in the usual representation, including zero as a one-digit palindrome. -/
def DecimalPalindrome (x : Nat) : Prop := x=0 ∨ ∃ h, DecimalReversal x x h

/-- Classification of the palindromic case in both directions, including zero. -/
theorem palindrome_classification {x : Nat} (pal : DecimalPalindrome x) :
    Admissible x ∧ Admissible (x^2) ↔ x=0 ∨ x=1 := by
  constructor
  · rintro ⟨hx,hs⟩
    rcases pal with hz|⟨h,rev⟩
    · exact Or.inl hz
    · exact Or.inr (positive_palindrome rev hx hs)
  · rintro (rfl|rfl)
    · have h : Admissible 0 := fun i => Or.inl (by simp [digit])
      exact ⟨h,by simpa using h⟩
    · have h : Admissible 1 := by
        intro i
        cases i with
        | zero => exact Or.inr (Or.inl rfl)
        | succ i =>
          have hp : 1 < (10:Nat)^(i+1) := Nat.one_lt_pow (by omega) (by decide)
          exact Or.inl (by simp [digit, Nat.div_eq_of_lt hp])
      exact ⟨h,by simpa using h⟩

end A136863
