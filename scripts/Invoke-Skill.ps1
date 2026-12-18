<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-accounting-tt99-2025-chart.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-accounting-tt99-2025-chart'
)

$ErrorActionPreference = 'Stop'
$SkillId = '046'
$SkillSlug = 'tax-accounting-tt99-2025-chart'
$RepoUrl = 'https://github.com/vbc-official/tax-accounting-tt99-2025-chart.git'

$RequiredInputs = @(
    @{ Field = 'Bảng cân đối tài khoản 31/12/2025'; Detail = 'Số dư cuối kỳ chi tiết đến cấp tiểu khoản của tất cả tài khoản theo TT 200/2014/TT-BTC.' },
    @{ Field = 'Phần mềm kế toán đang dùng'; Detail = 'Phiên bản phần mềm và khả năng hỗ trợ chuyển đổi danh mục tài khoản, mẫu BCTC theo TT 99/2025/TT-BTC.' },
    @{ Field = 'Đặc thù nghiệp vụ DN'; Detail = 'Các nghiệp vụ phát sinh thường xuyên: tài sản sinh học, bất động sản đầu tư, ngoại tệ, công cụ tài chính, thuế TNDN hoãn lại.' },
    @{ Field = 'Quy chế tài chính nội bộ'; Detail = 'Quy chế phân quyền, phê duyệt chứng từ và chính sách kế toán đang áp dụng.' }
)
$Checklist = @(
    'Bảng mapping chi tiết Hệ thống tài khoản từ TT 200/2014 sang TT 99/2025/TT-BTC.',
    'Biên bản chuyển số dư đầu kỳ 01/01/2026 cân đối 100%.',
    'Quy chế kế toán nội bộ cập nhật theo Thông tư 99/2025/TT-BTC.',
    'Bộ mẫu biểu Báo cáo tài chính năm 2026 chuẩn hóa trên phần mềm kế toán.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Chuyển đổi và hạch toán theo Chế độ kế toán Thông tư 99/2025/TT-BTC'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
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
