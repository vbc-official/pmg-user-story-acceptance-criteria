<#
.SYNOPSIS
PowerShell runner for standalone skill repository pmg-user-story-acceptance-criteria.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pmg-user-story-acceptance-criteria'
)

$ErrorActionPreference = 'Stop'
$SkillId = '252'
$SkillSlug = 'pmg-user-story-acceptance-criteria'
$RepoUrl = 'https://github.com/vbc-official/pmg-user-story-acceptance-criteria.git'

$RequiredInputs = @(
    @{ Field = 'Parent Epic or PRD Section'; Detail = 'Link or summary of the higher-level requirement and business outcome this story supports.' },
    @{ Field = 'Actor & Role Permissions'; Detail = 'Specific user persona or system actor, including authentication and authorization level.' },
    @{ Field = 'Business Rules & Validations'; Detail = 'Exact input limits, state transitions, pricing/tier gates, and error message expectations.' },
    @{ Field = 'Design & API References'; Detail = 'Links to UI mockups, copy strings, or API contract endpoints relevant to the slice.' }
)
$Checklist = @(
    'Vertically sliced user story with specific persona, action, and outcome statement.',
    'Numbered Given-When-Then scenarios covering happy path, validation errors, and permission boundaries.',
    'Explicit out-of-scope note and linked dependencies.',
    'Definition of Ready confirmation from Engineering and QA.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Crafting Testable User Stories and Given-When-Then Acceptance Criteria'
            Category = 'Product Management & Agile'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
