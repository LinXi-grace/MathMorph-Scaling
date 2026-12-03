import Mathlib
open Lean Elab Command

run_cmd do
  let env ← getEnv
  let out ← IO.FS.Handle.mk "/dev/stdout" .write
  let mut buffer := ""
  for (name, info) in env.constants.toList do
    let some i := env.getModuleIdxFor? name | continue
    let mod := env.header.moduleNames[i]!
    if mod.getRoot != `Mathlib then continue
    if let .thmInfo thm := info then
      let mathlib := fun n => match env.getModuleIdxFor? n with
        | some j => (env.header.moduleNames[j]!).getRoot == `Mathlib
        | none => false
      let deps := (thm.value.getUsedConstants.filter mathlib).map Name.toString
      buffer := buffer ++ Json.compress (toJson (name.toString, mod.toString, deps)) ++ "\n"
      if buffer.length > 65536 then
        out.putStr buffer
        buffer := ""
  out.putStr buffer
  out.flush
