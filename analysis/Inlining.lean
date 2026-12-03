import KernelStats
open Lean Elab Command
private def unfoldBinder (e : Expr) : Option Expr :=
  match e with
  | .letE _ _ v b _ => some (b.instantiate1 v)
  | .app (.app (.app (.app (.const fn _) _) _) v) (.lam _ _ b _) =>
    if fn == ``letFun then some (b.instantiate1 v) else none
  | _ => none

elab "#unfoldonce " n:ident : command => do
  let env ← getEnv
  let some (.thmInfo d) := env.find? n.getId | throwError "expected theorem"
  let newName := n.getId ++ `unfolded
  let value := d.value.replace unfoldBinder
  liftCoreM <| addDecl <| .thmDecl { d with name := newName, value := value }
  let id := mkIdent newName
  elabCommand (← `(#certificate $id))
