# Conversor de Texto para Áudio

Um pequeno utilitário em Python que converte texto digitado pelo usuário em um arquivo de áudio (MP3) usando o serviço gTTS (Google Text-to-Speech).

**Status:** Protótipo funcional — entrada interativa via `input()`.

**Funcionalidades principais**
- Converte texto digitado para áudio MP3.
- Usa `gTTS` para síntese de voz (idioma padrão: `pt`).

**Arquivo principal**: `conversor.py`

**Pré-requisitos**
- Python 3.7+ instalado
- Conexão com internet (gTTS faz chamadas à API do Google)
- Pacote Python `gtts`

Instale o `gTTS` com o pip:

```powershell
pip install gTTS
```

**Como usar (modo interativo)**
1. Abra o PowerShell e navegue até a pasta do projeto:

```powershell
cd "c:\Users\Aluno Manha\Downloads\Paulo\conversor-de-texto-para-audio"
```

2. Execute o script:

```powershell
python .\conversor.py
```

3. Digite o texto quando solicitado e pressione Enter. O arquivo `audio.mp3` será gerado na mesma pasta.

**Notas e melhorias sugeridas**
- Atualmente o script pede o texto via `input()`; para automação, é recomendável adicionar `argparse` para permitir passar texto direto pela linha de comando ou ler de arquivos.
- Em `conversor.py` a função principal chama `sys.exit()` em pontos de erro — recomenda-se mover a lógica de saída para um `main()` que trate erros, mantendo a função de conversão reutilizável (sem encerrar o processo internamente).
- Para controlar níveis de mensagens e facilitar debug, considere usar o módulo `logging` em vez de `print`.
- Teste outros códigos de idioma do `gTTS` (por exemplo `pt-br`) caso queira voz com pronúncia regional.

**Exemplo de uso alternativo (pipe/arquivo)**
Você pode adaptar o script para ler de um arquivo de texto e gerar um MP3 para automação. Um exemplo simples de comando (após adaptar o script para aceitar argumento `--input file.txt`) seria:

```powershell
python .\conversor.py --input texto.txt
```

**Contribuição**
- Abrir issue descrevendo o que deseja melhorar.
- Pull requests são bem-vindos — mantenha o estilo PEP8 e inclua testes quando aplicável.

