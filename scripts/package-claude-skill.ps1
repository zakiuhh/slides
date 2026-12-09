$ErrorActionPreference = 'Stop'

$repoRoot = Split-Path -Parent $PSScriptRoot
$outputDirectory = Join-Path $repoRoot 'dist'
$outputPath = Join-Path $outputDirectory 'slides.SKILL'
New-Item -ItemType Directory -Path $outputDirectory -Force | Out-Null

Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem

function Add-ZipFile {
    param(
        [System.IO.Compression.ZipArchive]$Archive,
        [string]$SourcePath,
        [string]$EntryName
    )

    $normalizedName = $EntryName.Replace('\', '/')
    $entry = $Archive.CreateEntry(
        $normalizedName,
        [System.IO.Compression.CompressionLevel]::Optimal
    )
    $sourceStream = [System.IO.File]::OpenRead($SourcePath)
    $entryStream = $entry.Open()
    try {
        $sourceStream.CopyTo($entryStream)
    }
    finally {
        $entryStream.Dispose()
        $sourceStream.Dispose()
    }
}

if (Test-Path $outputPath) {
    Remove-Item -LiteralPath $outputPath -Force
}

$archive = [System.IO.Compression.ZipFile]::Open(
    $outputPath,
    [System.IO.Compression.ZipArchiveMode]::Create
)

try {
    $skillFiles = @(
        'SKILL.md',
        'STYLE_PRESETS.md',
        'animation-patterns.md',
        'design-review-checklist.md',
        'design-sense.md',
        'html-template.md',
        'responsive-accessibility-checklist.md',
        'viewport-base.css'
    )
    foreach ($name in $skillFiles) {
        Add-ZipFile -Archive $archive `
            -SourcePath (Join-Path $repoRoot $name) `
            -EntryName "slides/$name"
    }

    Add-ZipFile -Archive $archive `
        -SourcePath (Join-Path $repoRoot 'LICENSE') `
        -EntryName 'slides/LICENSE'

    $runtimeScripts = @(
        'deploy.sh',
        'export-pdf.sh',
        'extract-pptx.py',
        'preview-qa.mjs'
    )
    foreach ($name in $runtimeScripts) {
        Add-ZipFile -Archive $archive `
            -SourcePath (Join-Path $repoRoot "scripts/$name") `
            -EntryName "slides/scripts/$name"
    }

    $templateRoot = Join-Path $repoRoot 'bold-template-pack'
    $templateRootPrefix = $templateRoot.TrimEnd([System.IO.Path]::DirectorySeparatorChar) + [System.IO.Path]::DirectorySeparatorChar
    Get-ChildItem -LiteralPath $templateRoot -File -Recurse |
        Sort-Object FullName |
        ForEach-Object {
            $relativePath = $_.FullName.Substring($templateRootPrefix.Length).Replace('\', '/')
            Add-ZipFile -Archive $archive `
                -SourcePath $_.FullName `
                -EntryName "slides/bold-template-pack/$relativePath"
        }
}
finally {
    $archive.Dispose()
}

Write-Host "Created $outputPath with normalized ZIP paths."
