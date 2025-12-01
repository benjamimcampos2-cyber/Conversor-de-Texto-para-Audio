# Importação de bibliotecas 
from gtts import gTTS
import sys # Biblioteca para manipulação de argumentos da linha de comando 

# Setap do programa

# 1-Definição do nome do arquivo de saída
Nome_ARQUIVO_MP3 = "audio.mp3" # Nome do arquivo de saída

# 2-Definição do idioma
IDIOMA_VOZ = "pt" # Idioma do texto (Português)

# Função principal
def converter_texto_digitado_em_audio():

    # apresentação do programa
    print("-" * 50)
    print("Conversor de Texto em Áudio")
    print("-" * 50)

    # entrada de dados
    print("Digite o texto que deseja converter em áudio:")
    print("(Pressione Enter para terminar a digitação)")
    
    # gravação do texto digitado
    conteudo_texto = input("\n Digite o texto: ")

    try:
        # validação do texto digitado
        if not conteudo_texto.strip():
            print("Erro: Nenhum texto foi digitado. Encerrando o programa.")
            sys.exit()

        # conversão do texto em áudio
        print("\nConvertendo o texto em áudio...")

        # Criação do objeto gTTS com o texto e dioma especificados
        tts = gTTS(text=conteudo_texto, lang=IDIOMA_VOZ, slow=False)
        tts.save(Nome_ARQUIVO_MP3) # Salvando o arquivo de áudio
        print(f"Áudio salvo como '{Nome_ARQUIVO_MP3}'")

        # conclusão do programa
        print("-" * 50)
        print("\nConversão concluída com sucesso!")
        print(f"O arquivo de áudio '{Nome_ARQUIVO_MP3}' foi criado.")
        print(f"Idioma da voz: {IDIOMA_VOZ}")
        print(f"Texto convertido: {conteudo_texto}")
        print("Obrigado por usar o Conversor de Texto em Áudio!")
        print("-" * 50)
    except Exception as e:
        print(f"Erro:Ocorreu um problema durante a conversão: {e}")
        sys.exit()

# Execução do programa
if __name__ == "__main__":
    converter_texto_digitado_em_audio()