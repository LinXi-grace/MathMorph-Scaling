import KernelStats
namespace Family
theorem step (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : d = 15 / 2 := by linarith only [h₀,h₁]
#certificate Family.step
theorem machine (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : 4 * d = 30 := by
  have h₂₁ : 4 * d = 30 := by linarith
  exact h₂₁
#certificate Family.machine
theorem base21 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 21 * d = 285 / 2 := by linarith only [h₀,h₁]
#certificate Family.base21
theorem available21 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 21 * d = 285 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available21
theorem used21 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 21 * d = 285 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used21
theorem machine_available21 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 21 * d = 285 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available21
theorem machine_used21 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 21 * d = 285 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used21
theorem base22 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 22 * d = 300 / 2 := by linarith only [h₀,h₁]
#certificate Family.base22
theorem available22 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 22 * d = 300 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available22
theorem used22 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 22 * d = 300 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used22
theorem machine_available22 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 22 * d = 300 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available22
theorem machine_used22 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 22 * d = 300 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used22
theorem base23 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 23 * d = 315 / 2 := by linarith only [h₀,h₁]
#certificate Family.base23
theorem available23 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 23 * d = 315 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available23
theorem used23 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 23 * d = 315 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used23
theorem machine_available23 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 23 * d = 315 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available23
theorem machine_used23 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 23 * d = 315 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used23
theorem base24 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 24 * d = 330 / 2 := by linarith only [h₀,h₁]
#certificate Family.base24
theorem available24 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 24 * d = 330 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available24
theorem used24 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 24 * d = 330 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used24
theorem machine_available24 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 24 * d = 330 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available24
theorem machine_used24 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 24 * d = 330 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used24
theorem base25 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 25 * d = 345 / 2 := by linarith only [h₀,h₁]
#certificate Family.base25
theorem available25 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 25 * d = 345 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available25
theorem used25 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 25 * d = 345 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used25
theorem machine_available25 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 25 * d = 345 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available25
theorem machine_used25 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 25 * d = 345 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used25
theorem base26 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 26 * d = 360 / 2 := by linarith only [h₀,h₁]
#certificate Family.base26
theorem available26 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 26 * d = 360 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available26
theorem used26 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 26 * d = 360 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used26
theorem machine_available26 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 26 * d = 360 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available26
theorem machine_used26 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 26 * d = 360 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used26
theorem base27 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 27 * d = 375 / 2 := by linarith only [h₀,h₁]
#certificate Family.base27
theorem available27 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 27 * d = 375 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available27
theorem used27 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 27 * d = 375 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used27
theorem machine_available27 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 27 * d = 375 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available27
theorem machine_used27 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 27 * d = 375 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used27
theorem base28 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 28 * d = 390 / 2 := by linarith only [h₀,h₁]
#certificate Family.base28
theorem available28 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 28 * d = 390 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available28
theorem used28 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 28 * d = 390 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used28
theorem machine_available28 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 28 * d = 390 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available28
theorem machine_used28 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 28 * d = 390 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used28
theorem base29 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 29 * d = 405 / 2 := by linarith only [h₀,h₁]
#certificate Family.base29
theorem available29 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 29 * d = 405 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available29
theorem used29 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 29 * d = 405 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used29
theorem machine_available29 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 29 * d = 405 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available29
theorem machine_used29 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 29 * d = 405 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used29
theorem base30 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 30 * d = 420 / 2 := by linarith only [h₀,h₁]
#certificate Family.base30
theorem available30 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 30 * d = 420 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available30
theorem used30 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 30 * d = 420 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used30
theorem machine_available30 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 30 * d = 420 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available30
theorem machine_used30 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 30 * d = 420 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used30
theorem base31 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 31 * d = 435 / 2 := by linarith only [h₀,h₁]
#certificate Family.base31
theorem available31 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 31 * d = 435 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available31
theorem used31 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 31 * d = 435 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used31
theorem machine_available31 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 31 * d = 435 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available31
theorem machine_used31 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 31 * d = 435 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used31
theorem base32 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 32 * d = 450 / 2 := by linarith only [h₀,h₁]
#certificate Family.base32
theorem available32 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 32 * d = 450 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available32
theorem used32 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 32 * d = 450 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used32
theorem machine_available32 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 32 * d = 450 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available32
theorem machine_used32 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 32 * d = 450 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used32
theorem base33 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 33 * d = 465 / 2 := by linarith only [h₀,h₁]
#certificate Family.base33
theorem available33 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 33 * d = 465 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available33
theorem used33 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 33 * d = 465 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used33
theorem machine_available33 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 33 * d = 465 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available33
theorem machine_used33 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 33 * d = 465 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used33
theorem base34 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 34 * d = 480 / 2 := by linarith only [h₀,h₁]
#certificate Family.base34
theorem available34 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 34 * d = 480 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available34
theorem used34 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 34 * d = 480 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used34
theorem machine_available34 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 34 * d = 480 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available34
theorem machine_used34 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 34 * d = 480 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used34
theorem base35 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 35 * d = 495 / 2 := by linarith only [h₀,h₁]
#certificate Family.base35
theorem available35 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 35 * d = 495 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available35
theorem used35 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 35 * d = 495 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used35
theorem machine_available35 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 35 * d = 495 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available35
theorem machine_used35 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 35 * d = 495 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used35
theorem base36 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 36 * d = 510 / 2 := by linarith only [h₀,h₁]
#certificate Family.base36
theorem available36 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 36 * d = 510 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available36
theorem used36 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 36 * d = 510 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used36
theorem machine_available36 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 36 * d = 510 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available36
theorem machine_used36 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 36 * d = 510 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used36
theorem base37 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 37 * d = 525 / 2 := by linarith only [h₀,h₁]
#certificate Family.base37
theorem available37 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 37 * d = 525 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available37
theorem used37 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 37 * d = 525 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used37
theorem machine_available37 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 37 * d = 525 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available37
theorem machine_used37 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 37 * d = 525 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used37
theorem base38 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 38 * d = 540 / 2 := by linarith only [h₀,h₁]
#certificate Family.base38
theorem available38 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 38 * d = 540 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available38
theorem used38 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 38 * d = 540 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used38
theorem machine_available38 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 38 * d = 540 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available38
theorem machine_used38 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 38 * d = 540 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used38
theorem base39 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 39 * d = 555 / 2 := by linarith only [h₀,h₁]
#certificate Family.base39
theorem available39 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 39 * d = 555 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available39
theorem used39 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 39 * d = 555 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used39
theorem machine_available39 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 39 * d = 555 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available39
theorem machine_used39 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 39 * d = 555 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used39
theorem base40 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 40 * d = 570 / 2 := by linarith only [h₀,h₁]
#certificate Family.base40
theorem available40 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 40 * d = 570 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available40
theorem used40 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 40 * d = 570 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used40
theorem machine_available40 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 40 * d = 570 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available40
theorem machine_used40 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 40 * d = 570 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used40
theorem base41 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 41 * d = 585 / 2 := by linarith only [h₀,h₁]
#certificate Family.base41
theorem available41 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 41 * d = 585 / 2 := by linarith only [h₀,h₁,step a d h₀ h₁]
#certificate Family.available41
theorem used41 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 41 * d = 585 / 2 := by linarith only [h₁,step a d h₀ h₁]
#certificate Family.used41
theorem machine_available41 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 41 * d = 585 / 2 := by linarith only [h₀,h₁,machine a d h₀ h₁]
#certificate Family.machine_available41
theorem machine_used41 (a d : ℝ) (h₀ : a + 6 * d = 30) (h₁ : a + 10 * d = 60) : a + 41 * d = 585 / 2 := by linarith only [h₁,machine a d h₀ h₁]
#certificate Family.machine_used41
end Family