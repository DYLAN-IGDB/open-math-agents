import A136863Gap

namespace A136863

/-- k 列低位已经通过的精确条件；数值不补充任何高位约束。 -/
def LowPrefix (x k : Nat) : Prop :=
  x < 10^k ∧ ∀ i, i<k → Allowed (digit x i) ∧ Allowed (digit (x^2) i)

private theorem unchanged_digit (v j t i : Nat) (hi : i<j) :
    digit (v+10^j*t) i = digit v i := by
  have hp : 10^j = 10^i*(10*10^(j-i-1)) := by
    calc
      10^j = 10^(i+(1+(j-i-1))) := by congr 1; omega
      _ = _ := by rw [Nat.pow_add, Nat.pow_add, Nat.pow_one]
  have ht : 10^j*t = 10^i*(10*(10^(j-i-1)*t)) := by rw [hp]; grind
  unfold digit
  rw [ht, Nat.add_mul_div_left _ _ (Nat.pow_pos (by decide))]
  omega

private theorem compatible (c : Nat) :
    ∃ d, (d=0 ∨ d=1 ∨ d=4) ∧ Allowed ((c+2*d)%10) := by
  by_cases z : Allowed (c%10)
  · exact ⟨0,Or.inl rfl,by simpa using z⟩
  by_cases o : Allowed ((c+2)%10)
  · exact ⟨1,Or.inr (Or.inl rfl),by simpa using o⟩
  refine ⟨4,Or.inr (Or.inr rfl),?_⟩
  unfold Allowed at *; omega

/-- 任一个位为 1 的合法低位前缀都可以续接。新输入位只需从 0,1,4
中选择。前缀树的任一节点都不会因下一列平方无合法数字而死亡。 -/
theorem extend_low_prefix {x k : Nat} (hk : 0<k) (hu : x%10=1)
    (h : LowPrefix x k) :
    ∃ d, (d=0 ∨ d=1 ∨ d=4) ∧ LowPrefix (x + 10^k*d) (k+1) := by
  let r := 10^k
  have hr : 0<r := Nat.pow_pos (by decide)
  have hx : x<r := h.1
  have hr10 : r=10*10^(k-1) := by
    change 10^k=_
    calc
      10^k = 10^((k-1)+1) := by congr 1; omega
      _ = _ := by rw [Nat.pow_succ, Nat.mul_comm]
  obtain ⟨d,hd,good⟩ := compatible (x^2/r)
  have hdA : Allowed d := by unfold Allowed; grind
  have hdsmall : d<10 := by omega
  have sq : (x+r*d)^2=x^2+r*(2*x*d+r*d*d) := by grind
  refine ⟨d,hd,?_,?_⟩
  · change x+r*d < 10^(k+1)
    rw [Nat.pow_succ]
    change x+r*d<r*10
    rcases hd with hz|hz|hz <;> subst d <;> omega
  · intro i hi
    rcases Nat.lt_or_ge i k with il|ig
    · change Allowed (digit (x+r*d) i) ∧ Allowed (digit ((x+r*d)^2) i)
      rw [sq, unchanged_digit x k d i il, unchanged_digit (x^2) k _ i il]
      exact h.2 i il
    · have eq : i=k := by omega
      subst i
      constructor
      · change Allowed ((x+r*d)/r%10)
        rw [Nat.add_mul_div_left _ _ hr, Nat.div_eq_of_lt hx, Nat.zero_add,
          Nat.mod_eq_of_lt hdsmall]
        exact hdA
      · change Allowed (((x+r*d)^2)/r%10)
        rw [sq, Nat.add_mul_div_left _ _ hr]
        have ex : 2*x*d = 2*d+10*(2*(x/10)*d) := by
          have hrem := Nat.mod_add_div x 10
          rw [hu] at hrem
          calc
            2*x*d = 2*(1+10*(x/10))*d := by rw [hrem]
            _ = _ := by grind
        have er : r*d*d = 10*(10^(k-1)*d*d) := by rw [hr10]; grind
        rw [ex,er]
        have same : (x^2/r+(2*d+10*(2*(x/10)*d)+10*(10^(k-1)*d*d)))%10 =
            (x^2/r+2*d)%10 := by omega
        rw [same]; exact good

end A136863