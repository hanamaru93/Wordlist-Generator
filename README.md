![Wordlist Generator Banner](./images/banner.png)
# Wordlist Generator
### by Hanamaru

### O objetivos desse programa são para fins didáticos.

#### Os objetivos gerais são de um programa que:
- Ler um arquivo .txt
- Extraia Palavras
- Normalize o texto
- Gere uma wordlist
- Salve o resultado em um novo arquivo
- Deve funcionar via linha de comando(CMD/Bash)

## Contexto na Segurança Ofensiva

#### Wordlist são usadas em:
- Bruteforce de login
- Ataques de dicionário
- Fuzzing
- Enumeração de diretórios
- OSINT

## Exemplo de uso:

```
python wordlist_generator.py ./nome_do_arquivo_de_entrada.txt ./nome_do_arquivo_de_saida.txt

``` 
OBS: caso esteja usando ubuntu ou debian use:

```
python3 wordlist_generator.py ./nome_do_arquivo_de_entrada.txt ./nome_do_arquivo_de_saida.txt

```

O arquivo example.txt é um texto de exemplo
