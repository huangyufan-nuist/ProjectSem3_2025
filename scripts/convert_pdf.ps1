param(
    [string]$Docx = "$PSScriptRoot\..\docs\report.docx",
    [string]$Pdf = "$PSScriptRoot\..\docs\report.pdf"
)

$docxResolved = (Resolve-Path $Docx).Path
$pdfResolved = [System.IO.Path]::GetFullPath($Pdf)

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($docxResolved)
    foreach ($toc in $doc.TablesOfContents) { $toc.Update() }
    $doc.Fields.Update() | Out-Null
    foreach ($sec in $doc.Sections) {
        $footer = $sec.Footers.Item(1)
        $footer.Range.Text = ""
        $footer.Range.ParagraphFormat.Alignment = 1
        $footer.Range.Fields.Add($footer.Range, 33) | Out-Null
        $footer.Range.Fields.Update() | Out-Null
    }
    $doc.Save()
    $doc.SaveAs([ref]$pdfResolved, [ref]17)
    $doc.Close($false)
    & python "$PSScriptRoot\add_pdf_page_numbers.py"
    Write-Host "PDF saved: $pdfResolved"
}
finally {
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
}
