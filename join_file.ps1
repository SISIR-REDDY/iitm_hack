# Reassemble DREAMER.mat from parts
$inputDir = "c:\neuro\DREAMER-EEG-Emotion-Recognition\DREAMER_parts"
$outputFile = "c:\neuro\DREAMER-EEG-Emotion-Recognition\DREAMER_reassembled.mat"

Write-Host "Reassembling DREAMER.mat from parts..."

# Get all parts in order
$parts = Get-ChildItem -Path $inputDir -Filter "DREAMER.mat.part*" | Sort-Object Name

if ($parts.Count -eq 0) {
    Write-Host "Error: No parts found in $inputDir"
    exit 1
}

Write-Host "Found $($parts.Count) parts"

# Create output file
$writer = [System.IO.File]::Create($outputFile)

foreach ($part in $parts) {
    Write-Host "Processing: $($part.Name)"
    $bytes = [System.IO.File]::ReadAllBytes($part.FullName)
    $writer.Write($bytes, 0, $bytes.Length)
}

$writer.Close()

Write-Host "`nDone! Reassembled file: $outputFile"
Write-Host "Size: $([Math]::Round((Get-Item $outputFile).Length/1MB, 2)) MB"
