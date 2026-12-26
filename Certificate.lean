import Std

/- Integer certificates for the numerical enclosure and the finite range
   of the two-value theorem. The analytic reductions are in the paper. -/
namespace DepthProfile
set_option maxRecDepth 12000
set_option maxHeartbeats 6000000

def scale : Nat := 10^26
def base : Nat := 10^17
def left : Nat := 88315748136308254
def right : Nat := left+1

-- Lower endpoint in units of 1/scale for log(p/q), with 1 ≤ p/q ≤ 2.
def logSum (p q : Nat) : Nat :=
  ((List.range 32).map (fun i =>
    let j := 2*i+1
    (2*scale*(p-q)^j) / (j*(p+q)^j))).sum

def num (a : Nat) : Nat := base^2 + a*base - 2*a^2
def den (a : Nat) : Nat := 2*a*base
def first (a : Nat) : Nat := logSum (a*(base+a)) (base^2)
def second (a : Nat) : Nat := 4*logSum 2 1 + logSum (base+a) (16*(base-a))

def domain (a : Nat) : Bool :=
  decide (0 < a ∧ a < base ∧ base^2 ≤ a*(base+a) ∧ a*(base+a) ≤ 2*base^2 ∧
    16*(base-a) ≤ base+a ∧ base+a ≤ 32*(base-a))

theorem endpoints : domain left = true ∧ domain right = true ∧
    (first left+33)*den left < num left*second left ∧
    num right*(second right+165) < first right*den right ∧
    1829929624154043*den right < num right*10^16 ∧
    num left*10^16 < 1829929624154045*den left := by decide +kernel
#print axioms endpoints

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fact n

def choose (n k : Nat) : Nat :=
  if k ≤ n then fact n / (fact k * fact (n-k)) else 0

def good (n d : Nat) : Bool :=
  0 < d && (List.range (n-d+1)).all (fun j =>
    j % 2 == 0 ||
    decide (choose (n-d) j + choose (d+j-1) (d-1) ≤ choose (d+n+j-2) (d-1)))

def check (n : Nat) : Bool :=
  let d := (1829929624154043*n + 10^16-1) / 10^16
  d == (1829929624154045*n + 10^16-1) / 10^16 &&
  !(good n (d-1)) && good n (d+1)

def block (n length : Nat) : Bool :=
  (List.range length).all fun i => check (n+i)

theorem range0 : block 2 10 = true := by decide +kernel
#print axioms range0
theorem range1 : block 12 10 = true := by decide +kernel
#print axioms range1
theorem range2 : block 22 10 = true := by decide +kernel
#print axioms range2
theorem range3 : block 32 10 = true := by decide +kernel
#print axioms range3
theorem range4 : block 42 10 = true := by decide +kernel
#print axioms range4
theorem range5 : block 52 10 = true := by decide +kernel
#print axioms range5
theorem range6 : block 62 10 = true := by decide +kernel
#print axioms range6
theorem range7 : block 72 10 = true := by decide +kernel
#print axioms range7
theorem range8 : block 82 10 = true := by decide +kernel
#print axioms range8
theorem range9 : block 92 8 = true := by decide +kernel
#print axioms range9
end DepthProfile
