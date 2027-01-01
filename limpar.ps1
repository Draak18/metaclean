$ErrorActionPreference = 'Stop'
try {
    Add-Type -AssemblyName System.Windows.Forms
    $dialog = New-Object System.Windows.Forms.FolderBrowserDialog
    $dialog.Description = 'Escolha a pasta com as fotos e videos.'
    if ($dialog.ShowDialog() -ne 'OK') { exit 0 }
    $pasta = Get-Item -LiteralPath $dialog.SelectedPath
    if ($null -eq $pasta.Parent) { throw 'Escolha uma pasta, nao o disco inteiro.' }
    $saida = Join-Path $pasta.Parent.FullName ($pasta.Name + '_limpos_' + (Get-Date -Format 'yyyyMMdd_HHmmss'))

    $texto = Read-Host 'Data das copias (dd/MM/aaaa HH:mm), ou Enter para usar a data atual'
    $data = $null
    if ($texto) {
        $data = [datetime]::ParseExact($texto, 'dd/MM/yyyy HH:mm', [cultureinfo]::InvariantCulture)
    }

    $extra = @()
    if ((Read-Host 'Manter as legendas dos videos? (s/N)') -eq 's') { $extra = @('--manter-legendas') }

    & "$PSScriptRoot\python\python.exe" -u "$PSScriptRoot\limpar_metadados.py" $pasta.FullName $saida --exiftool "$PSScriptRoot\exiftool\exiftool.exe" --ffmpeg "$PSScriptRoot\ffmpeg\bin\ffmpeg.exe" @extra
    if ($LASTEXITCODE -ne 0) { throw 'A limpeza terminou com erros. Veja a janela.' }
    if (-not (Test-Path -LiteralPath $saida)) { throw 'Nenhuma foto ou video suportado.' }

    if ($data) {
        $itens = @(Get-Item -LiteralPath $saida) + @(Get-ChildItem -LiteralPath $saida -Recurse -Force)
        foreach ($item in $itens) {
            $item.CreationTime = $data
            $item.LastWriteTime = $data
            $item.LastAccessTime = $data
        }
    }

    Start-Process explorer.exe -ArgumentList "`"$saida`""
    Read-Host 'Concluido. Pressione Enter para fechar'
} catch {
    Write-Host $_.Exception.Message -ForegroundColor Red
    exit 1
}