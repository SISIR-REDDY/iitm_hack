# Split DREAMER.mat into 25MB parts for email
$sourceFile = "c:\neuro\DREAMER-EEG-Emotion-Recognition\DREAMER.mat"
$outputDir = "c:\neuro\DREAMER-EEG-Emotion-Recognition\DREAMER_parts"
$partSizeMB = 25

# Create output directory
if (!(Test-Path $outputDir)) {
    New-Item -ItemType Directory -Path $outputDir | Out-Null
}

# Get file info
$file = Get-Item $sourceFile
$fileSize = $file.Length
$partSize = $partSizeMB * 1MB
$parts = [Math]::Ceiling($fileSize / $partSize)

Write-Host "File size: $([Math]::Round($fileSize/1MB, 2)) MB"
Write-Host "Splitting into $parts parts of ${partSizeMB}MB each..."

# Read and split file
$reader = [System.IO.File]::OpenRead($sourceFile)
$buffer = New-Object byte[] $partSize

for ($i = 1; $i -le $parts; $i++) {
    $outputFile = Join-Path $outputDir ("DREAMER.mat.part{0:D3}" -f $i)
    $bytesRead = $reader.Read($buffer, 0, $partSize)
    
    if ($bytesRead -gt 0) {
        [System.IO.File]::WriteAllBytes($outputFile, $buffer[0..($bytesRead-1)])
        Write-Host "Created: DREAMER.mat.part$("{0:D3}" -f $i) - $([Math]::Round($bytesRead/1MB, 2)) MB"
    }
}

$reader.Close()
Write-Host "`nDone! Created $parts parts in: $outputDir"
Write-Host "`nTo reassemble, run: join_file.ps1"
