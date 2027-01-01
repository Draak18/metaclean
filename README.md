# Metaclean
_Remove metadados de fotos e vídeos no Windows e Linux, sem alterar os originais_

## Função do Metaclean
- Cria cópias limpas em uma nova pasta
- Processa subpastas
- Permite escolher a data das cópias e manter ou remover as legendas de vídeos
- Ignora arquivos RAW e remove capas e trilhas de dados dos vídeos

## Usando no Windows
_Escolha uma das opções para obter o projeto_

### Opção 1: Pasta Pronta
1. Baixe o `.zip` na aba "Releases" e extraia

### Opção 2: Montando sua Pasta
1. Baixe os códigos em "Code" > "Download ZIP" e extraia
2. Baixe o [Python](https://www.python.org/downloads/windows/)
    - Escolha "Windows embeddable package (64-bit)" e extraia na pasta `python`
3. Baixe o [ExifTool](https://exiftool.org) para Windows
    - Extraia na pasta `exiftool` e renomeie `exiftool(-k).exe` para `exiftool.exe`
    - Mantenha a pasta `exiftool_files` junto do programa
4. Baixe o [FFmpeg](https://www.gyan.dev/ffmpeg/builds/)
    - Escolha "release essentials" e extraia na pasta `ffmpeg`
5. Confira se os caminhos ficaram assim, sem pastas extras no meio
    - `python\python.exe`
    - `exiftool\exiftool.exe`
    - `ffmpeg\bin\ffmpeg.exe`

### Executando
1. Abra `abrir_limpador.cmd`
2. Escolha na janela a pasta com as fotos e os vídeos
3. Responda às perguntas

## Usando no Linux
_No Linux, a data de criação dos arquivos não é alterada_
1. Baixe os códigos em "Code" > "Download ZIP" e extraia
2. Instale os programas (Ubuntu, Debian ou Mint)
    ```bash
    sudo apt update
    sudo apt install python3 ffmpeg libimage-exiftool-perl
    ```
3. Na pasta do projeto, execute `bash limpar.sh`
4. Digite o caminho da pasta com as fotos e os vídeos
5. Responda às perguntas

## Perguntas
- **Data das cópias:** digite no formato `10/10/2000 12:30` ou aperte Enter para usar a atual
- **Manter as legendas dos vídeos?** digite `s` para manter ou aperte Enter para remover. O texto das legendas mantidas não é limpo
