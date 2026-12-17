<#
.SYNOPSIS
PowerShell runner for ai-shopee-seller.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Template', 'Validate')]
    [string]$Mode = 'Info',
    [string]$Path = ''
)

$ErrorActionPreference = 'Stop'
$SkillSlug = 'ai-shopee-seller'
$Fields = @('goal', 'context', 'audience', 'outputFormat')

$SuggestedPrompts = @(
    'Người dùng cần đặt tên sản phẩm mới hoặc sửa tên sản phẩm cũ để lên top tìm kiếm tự nhiên (Shopee SEO)',
    'Người dùng muốn viết lại phần mô tả sản phẩm dài dòng thành cấu trúc thuyết phục, rõ thông số và chính sách bảo hành',
    'Người dùng cần lên brief/kịch bản chụp hoặc thiết kế 1 ảnh bìa + 9 ảnh chi tiết chuẩn Shopee Mall / Shop Yêu Thích'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{ Slug = $SkillSlug; Title = 'AI Shopee Seller - Create Shopee SEO titles, descriptions, and product visuals | Tạo tiêu đề, mô tả và ảnh sản phẩm trên Shopee'; Fields = ($Fields -join ', ') } | Format-List
    }
    'Template' {
        $out = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($f in $Fields) { $tpl[$f] = '' }
        $tpl | ConvertTo-Json | Set-Content -Path $out -Encoding UTF8
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide -Path to JSON." }
        $obj = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @($Fields | Where-Object { [string]::IsNullOrWhiteSpace([string]$obj.$_) })
        [PSCustomObject]@{ Slug = $SkillSlug; Ready = ($missing.Count -eq 0); Missing = $missing } | ConvertTo-Json
    }
}
