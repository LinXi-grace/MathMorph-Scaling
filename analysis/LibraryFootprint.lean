import Mathlib
open Lean Elab Command

elab "#libraryFootprint " goal:ident : command => do
  let env ← getEnv
  let some (.thmInfo theoremInfo) := env.find? goal.getId | throwError "target theorem missing"
  let direct := theoremInfo.value.getUsedConstants
  let mut todo := direct.toList
  let mut seen : NameSet := {}
  let mut libs : Array String := #[]
  let mut thms : Array String := #[]
  let mut locals : Array String := #[]
  while !todo.isEmpty do
    let n := todo.head!
    todo := todo.tail!
    if seen.contains n then continue
    seen := seen.insert n
    if let some i := env.getModuleIdxFor? n then
      if (env.header.moduleNames[i]!).getRoot == `Mathlib then
        libs := libs.push n.toString
        if let some (.thmInfo _) := env.find? n then thms := thms.push n.toString
    else if let some decl := env.find? n then
      locals := locals.push n.toString
      if let some v := decl.value? then todo := v.getUsedConstants.toList ++ todo
  let directLib := direct.filter fun n => match env.getModuleIdxFor? n with
    | some i => (env.header.moduleNames[i]!).getRoot == `Mathlib
    | none => false
  logInfo m!"FOOTPRINT {Json.compress (toJson (directLib.map Name.toString, libs, thms, locals))}"
