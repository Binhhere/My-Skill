param(
    [string]$RegistryPath = "$env:USERPROFILE\.codex\repos\local\binh-skills\registry.json",
    [switch]$CheckOnly
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath $RegistryPath)) {
    throw "Registry not found: $RegistryPath"
}

$RegistryPath = [System.IO.Path]::GetFullPath((Resolve-Path -LiteralPath $RegistryPath).Path)
$registry = Get-Content -Raw -Encoding UTF8 -LiteralPath $RegistryPath | ConvertFrom-Json
$registryRoot = Split-Path -Parent $RegistryPath

function Resolve-RegistryPath([string]$Value) {
    if ([string]::IsNullOrWhiteSpace($Value)) { throw "Registry path value is empty." }
    $expanded = [Environment]::ExpandEnvironmentVariables($Value)
    if ($expanded.StartsWith('~')) {
        $expanded = Join-Path $HOME ($expanded.Substring(1).TrimStart('\','/'))
    }
    if (-not [System.IO.Path]::IsPathRooted($expanded)) {
        $expanded = Join-Path $registryRoot $expanded
    }
    return [System.IO.Path]::GetFullPath($expanded)
}

$linkRoot = Resolve-RegistryPath $registry.skill_link_root
$catalogPath = Resolve-RegistryPath $registry.catalog_path
$managedLinksPath = Resolve-RegistryPath $registry.managed_links_path

if (-not $CheckOnly) {
    New-Item -ItemType Directory -Path $linkRoot -Force | Out-Null
    New-Item -ItemType Directory -Path (Split-Path -Parent $catalogPath) -Force | Out-Null
    New-Item -ItemType Directory -Path (Split-Path -Parent $managedLinksPath) -Force | Out-Null
}

$repoResults = @()
$catalog = @()

foreach ($repo in $registry.repositories) {
    $repoPath = Resolve-RegistryPath ([string]$repo.path)
    $status = "local"
    $beforeCommit = $null
    $afterCommit = $null
    $message = ""

    if ($repo.kind -eq "git") {
        if (-not (Test-Path -LiteralPath (Join-Path $repoPath ".git"))) {
            if ($CheckOnly) {
                $status = "missing"
                $message = "Repository is not cloned."
            } else {
                $parent = Split-Path -Parent $repoPath
                New-Item -ItemType Directory -Path $parent -Force | Out-Null
                & git clone $repo.url $repoPath
                if ($LASTEXITCODE -ne 0) { throw "Clone failed: $($repo.id)" }
                $status = "cloned"
            }
        }

        if (Test-Path -LiteralPath (Join-Path $repoPath ".git")) {
            $beforeCommit = (& git -C $repoPath rev-parse HEAD).Trim()
            $dirty = @(& git -C $repoPath status --porcelain)
            & git -C $repoPath fetch --prune
            if ($LASTEXITCODE -ne 0) {
                $status = "failed"
                $message = "git fetch failed."
            } elseif ($dirty.Count -gt 0) {
                $status = "skipped-dirty"
                $message = "Local changes detected; update skipped."
            } else {
                $upstream = (& git -C $repoPath rev-parse --abbrev-ref --symbolic-full-name '@{upstream}' 2>$null)
                if ($LASTEXITCODE -ne 0 -or -not $upstream) {
                    $status = "no-upstream"
                    $message = "No upstream tracking branch."
                } else {
                    $behindText = (& git -C $repoPath rev-list --count 'HEAD..@{upstream}').Trim()
                    $behind = [int]$behindText
                    if ($behind -gt 0) {
                        if ($CheckOnly) {
                            $status = "update-available"
                            $message = "$behind commit(s) behind."
                        } else {
                            & git -C $repoPath pull --ff-only
                            if ($LASTEXITCODE -ne 0) {
                                $status = "failed"
                                $message = "Fast-forward pull failed."
                            } else {
                                $status = "updated"
                                $message = "Updated by $behind commit(s)."
                            }
                        }
                    } elseif ($status -ne "cloned") {
                        $status = "current"
                        $message = "Already current."
                    }
                }
            }
            $afterCommit = (& git -C $repoPath rev-parse HEAD).Trim()
        }
    } elseif (Test-Path -LiteralPath (Join-Path $repoPath ".git")) {
        $afterCommit = (& git -C $repoPath rev-parse HEAD).Trim()
    }

    $activeNames = @()
    $hasActiveFilter = $null -ne $repo.active_skill_names
    if ($hasActiveFilter) {
        $activeNames = @($repo.active_skill_names)
    }

    foreach ($relativeRoot in @($repo.skill_roots)) {
        $skillRoot = Join-Path $repoPath $relativeRoot
        if (-not (Test-Path -LiteralPath $skillRoot)) { continue }

        $skillFiles = Get-ChildItem -LiteralPath $skillRoot -Recurse -File -Filter "SKILL.md"
        foreach ($skillFile in $skillFiles) {
            $relative = $skillFile.FullName.Substring($skillRoot.Length).TrimStart('\')
            $segments = $relative -split '\\'
            $excluded = $false
            foreach ($segment in @($repo.exclude_segments)) {
                if ($segments -contains $segment) {
                    $excluded = $true
                    break
                }
            }
            if ($excluded) { continue }

            $skillDir = $skillFile.Directory.FullName
            $frontmatterName = Select-String -LiteralPath $skillFile.FullName -Pattern '^name:\s*["'']?([^"'']+)["'']?\s*$' |
                Select-Object -First 1
            if ($frontmatterName) {
                $skillName = $frontmatterName.Matches[0].Groups[1].Value.Trim()
            } else {
                $skillName = $skillFile.Directory.Name
            }

            $skillLines = Get-Content -Encoding UTF8 -LiteralPath $skillFile.FullName
            $description = ""
            for ($lineIndex = 0; $lineIndex -lt [Math]::Min($skillLines.Count, 80); $lineIndex++) {
                if ($skillLines[$lineIndex] -match '^description:\s*(.*)$') {
                    $descriptionValue = $Matches[1].Trim()
                    if ($descriptionValue -in @('>', '>-', '|', '|-')) {
                        $parts = @()
                        for ($nextIndex = $lineIndex + 1; $nextIndex -lt $skillLines.Count; $nextIndex++) {
                            $nextLine = $skillLines[$nextIndex]
                            if ($nextLine -eq '---' -or $nextLine -notmatch '^\s+') { break }
                            if (-not [string]::IsNullOrWhiteSpace($nextLine)) {
                                $parts += $nextLine.Trim()
                            }
                        }
                        $description = ($parts -join ' ')
                    } else {
                        $description = $descriptionValue.Trim('"').Trim("'")
                    }
                    break
                }
            }

            $active = if ($hasActiveFilter) {
                $activeNames -contains $skillName
            } else {
                $true
            }

            $linkName = (($repo.id + "--" + $skillName) -replace '[^a-zA-Z0-9._-]', '-').ToLowerInvariant()
            $catalog += [pscustomobject]@{
                name = $skillName
                description = $description
                repository = $repo.id
                repository_kind = $repo.kind
                repository_url = $repo.url
                repository_commit = $afterCommit
                repository_topics = @($repo.topics)
                skill_path = $skillFile.FullName
                active = $active
                link_name = if ($active) { $linkName } else { $null }
            }
        }
    }

    $repoResults += [pscustomobject]@{
        id = $repo.id
        status = $status
        before = $beforeCommit
        after = $afterCommit
        message = $message
    }
}

if ($CheckOnly) {
    $repoResults | Format-Table -AutoSize
    "Catalog entries discoverable: $($catalog.Count)"
    "Check only: no catalog or junctions written."
    return
}

$oldManagedLinks = @()
if (Test-Path -LiteralPath $managedLinksPath) {
    $parsedManagedLinks = Get-Content -Raw -Encoding UTF8 -LiteralPath $managedLinksPath | ConvertFrom-Json
    foreach ($parsedManagedLink in $parsedManagedLinks) {
        $oldManagedLinks += [string]$parsedManagedLink
    }
}

$newManagedLinks = @()
foreach ($skill in @($catalog | Where-Object { $_.active })) {
    $linkPath = Join-Path $linkRoot $skill.link_name
    $targetPath = Split-Path -Parent $skill.skill_path

    if (Test-Path -LiteralPath $linkPath) {
        $item = @(Get-Item -LiteralPath $linkPath -Force)[0]
        if ([string]::IsNullOrWhiteSpace([string]$item.LinkType)) {
            throw "Refusing to replace non-link path: $linkPath"
        }
        if ($item.Target -ne $targetPath) {
            [System.IO.Directory]::Delete($linkPath, $false)
            New-Item -ItemType Junction -Path $linkPath -Target $targetPath | Out-Null
        }
    } else {
        New-Item -ItemType Junction -Path $linkPath -Target $targetPath | Out-Null
    }
    $newManagedLinks += $linkPath
}

foreach ($oldLink in $oldManagedLinks) {
    $oldLink = [System.IO.Path]::GetFullPath($oldLink)
    if ((Split-Path -Parent $oldLink) -ne $linkRoot.TrimEnd('\','/')) {
        throw "Refusing to remove managed link outside configured link root: $oldLink"
    }
    if ($newManagedLinks -notcontains $oldLink -and (Test-Path -LiteralPath $oldLink)) {
        $item = @(Get-Item -LiteralPath $oldLink -Force)[0]
        if (-not [string]::IsNullOrWhiteSpace([string]$item.LinkType)) {
            [System.IO.Directory]::Delete($oldLink, $false)
        }
    }
}

$catalog |
    Sort-Object repository, name |
    ConvertTo-Json -Depth 6 |
    Set-Content -LiteralPath $catalogPath -Encoding UTF8

$newManagedLinks |
    Sort-Object |
    ConvertTo-Json |
    Set-Content -LiteralPath $managedLinksPath -Encoding UTF8

$repoResults | Format-Table -AutoSize
"Catalog entries: $($catalog.Count)"
"Active managed links: $($newManagedLinks.Count)"
