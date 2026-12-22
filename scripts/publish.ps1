[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidatePattern('^\d+\.\d+\.\d+$')][string]$Version,
    [Parameter(Mandatory)][ValidateRange(33,2147483647)][int]$VersionCode,
    [Parameter(Mandatory)][string]$NotesFile,
    [switch]$Publish
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$blblRoot = Split-Path -Parent $PSScriptRoot
Push-Location $blblRoot
try {
    if ((git branch --show-current) -ne 'main') { throw 'Switch to a reviewed main branch before releasing.' }
    if (git status --porcelain) { throw 'Commit task changes before releasing; working tree must be clean.' }
    $blblRemote = git remote get-url origin
    if ($blblRemote -notin @('https://github.com/skycityzy/blbl.git','git@github.com:skycityzy/blbl.git')) { throw 'Unexpected origin repository.' }
    $blblVersionFile = Join-Path $blblRoot 'version.properties'
    $blblCurrent = ConvertFrom-StringData (Get-Content -LiteralPath $blblVersionFile -Raw)
    if ([version]$Version -le [version]$blblCurrent.versionName -or $VersionCode -le [int]$blblCurrent.versionCode) { throw 'Version and versionCode must both increase.' }
    $blblNotes = (Get-Content -LiteralPath (Resolve-Path -LiteralPath $NotesFile).Path -Raw -Encoding utf8).Trim()
    if ([string]::IsNullOrWhiteSpace($blblNotes)) { throw 'Release notes must not be empty.' }
    $blblTag = "v$Version"
    git fetch origin main
    if ($LASTEXITCODE -ne 0) { throw 'Could not fetch main.' }
    if ((git rev-parse HEAD) -ne (git rev-parse origin/main)) { throw 'Local main differs from origin/main.' }
    $blblExisting = git ls-remote --tags origin "refs/tags/$blblTag"
    if ($LASTEXITCODE -ne 0 -or $blblExisting) { throw 'Could not verify tag absence, or tag already exists.' }
    Write-Output "Repository: skycityzy/blbl; new release: $blblTag; versionCode: $VersionCode"
    if (-not $Publish) { Write-Output 'Preview complete. Add -Publish to commit the version, push its tag, and run signed release CI.'; return }
    $blblEncoding = [Text.UTF8Encoding]::new($false)
    [IO.File]::WriteAllText($blblVersionFile, "versionName=$Version`nversionCode=$VersionCode`n", $blblEncoding)
    $blblChangelog = Join-Path $blblRoot 'CHANGELOG.md'
    $blblHistory = (Get-Content -LiteralPath $blblChangelog -Raw -Encoding utf8) -replace '^# 自维护版更新日志\s*',''
    [IO.File]::WriteAllText($blblChangelog, "# 自维护版更新日志`n`n## $Version`n`n$blblNotes`n`n$blblHistory", $blblEncoding)
    git add -- version.properties CHANGELOG.md
    git diff --cached --check
    if ($LASTEXITCODE -ne 0) { throw 'Release diff validation failed.' }
    git commit -m "release: $blblTag"
    if ($LASTEXITCODE -ne 0) { throw 'Release commit failed.' }
    git tag -a $blblTag -m "Blbl $blblTag"
    if ($LASTEXITCODE -ne 0) { throw 'Tag creation failed.' }
    git push --atomic origin main "refs/tags/$blblTag"
    if ($LASTEXITCODE -ne 0) { throw 'Atomic push failed. Inspect state before retrying; no force push.' }
    Write-Output "Signed release workflow started: https://github.com/skycityzy/blbl/actions"
} finally { Pop-Location }
