param(
    [Parameter(Mandatory = $true)]
    [string]$DocumentPath
)

$userPath = [System.Environment]::GetEnvironmentVariable('Path', 'User')
$machinePath = [System.Environment]::GetEnvironmentVariable('Path', 'Machine')
$env:Path = ((($userPath + ';' + $machinePath) -split ';') | Where-Object {
    $_ -and ($_ -ne 'C:\terraform.exe')
}) -join ';'

$pdfLatex = 'C:\Users\rafim\AppData\Local\Programs\MiKTeX\miktex\bin\x64\pdflatex.exe'
if (-not (Test-Path -LiteralPath $pdfLatex)) {
    Write-Error "MiKTeX pdflatex not found at: $pdfLatex"
    exit 1
}

$resolvedDocument = (Resolve-Path -LiteralPath $DocumentPath).Path
$documentDir = Split-Path -LiteralPath $resolvedDocument -Parent
$documentName = Split-Path -LiteralPath $resolvedDocument -Leaf

Push-Location $documentDir
try {
    $commonArgs = @(
        '-synctex=1'
        '-interaction=nonstopmode'
        '-file-line-error'
        $documentName
    )

    & $pdfLatex @commonArgs
    if ($LASTEXITCODE -ne 0) {
        exit $LASTEXITCODE
    }

    & $pdfLatex @commonArgs
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}