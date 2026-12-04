# Windows PowerShell: syncs meanwhile-mayank-style-reels and portable-video-formula into all local agent skill folders.
# Usage: .\install.ps1
$skills = @("meanwhile-mayank-style-reels", "portable-video-formula")
$targets = @(
  "$HOME\.gemini\config\skills",
  "$HOME\.claude\skills",
  "$HOME\.agents\skills",
  "$HOME\.gemini\skills",
  "$HOME\.gemini\antigravity\skills"
)

foreach ($skill in $skills) {
  $src = Join-Path $PSScriptRoot ".claude\skills\$skill"
  if (-not (Test-Path $src)) { continue }
  foreach ($t in $targets) {
    New-Item -ItemType Directory -Force -Path $t | Out-Null
    $dst = Join-Path $t $skill
    if (Test-Path $dst) { Remove-Item -Recurse -Force $dst }
    Copy-Item -Recurse $src $dst
    Write-Host "installed -> $dst"
  }
}
Write-Host "All global skill copies synced (native PowerShell & GitHub Actions ready)."
