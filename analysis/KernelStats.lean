import Mathlib
open Lean Elab Command

private def children : Expr → List Expr
  | .app f a => [f, a]
  | .lam _ t b _ | .forallE _ t b _ => [t,b]
  | .letE _ t v b _ => [t,v,b]
  | .mdata _ b | .proj _ _ b => [b]
  | _ => []

private partial def visit (e : Expr) : StateM (Std.HashMap Expr (Nat × Nat)) (Nat × Nat) := do
  if let some a := (← get).get? e then return a
  let mut size := 1
  let mut depth := 1
  for c in children e do
    let (s,d) ← visit c
    size := size+s
    depth := max depth (d+1)
  modify (·.insert e (size, depth))
  return (size, depth)

elab "#certificate " n:ident : command => do
  let env ← getEnv
  let some (.thmInfo d) := env.find? n.getId | throwError "expected theorem"
  let ((size, depth), cache) := (visit d.value).run {}
  logInfo m!"CERT {size} {depth} {cache.size}"
