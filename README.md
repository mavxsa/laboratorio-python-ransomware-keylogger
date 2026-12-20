# Laboratório Python — Simulação de Ransomware e Keylogger

Projeto prático desenvolvido para o desafio da DIO. O laboratório demonstra, em ambiente local e controlado, conceitos de criptografia de arquivos, registro explícito de teclas em uma janela própria e medidas defensivas.

> **Limites de segurança:** o ransomware cria cópias criptografadas apenas dos arquivos `.txt` dentro de `ransomware/arquivos_teste/`; não apaga nem altera os originais. O simulador de teclado registra somente as teclas digitadas no campo de texto da própria janela. Não há captura global, ocultação, persistência ou envio de dados por e-mail.

## Requisitos

- Windows 11
- Python 3.13
- Biblioteca `cryptography`

## Estrutura do projeto

```text
laboratorio-python-malware-simulado/
├── README.md
├── .gitignore
├── requirements.txt
├── defesa/
│   └── medidas_protecao.md
├── evidencias/
│   ├── 01-criptografia.png
│   ├── 02-descriptografia.png
│   └── 03-keylogger.png
├── keylogger/
│   └── simulador.py
└── ransomware/
    ├── arquivos_teste/
    │   └── exemplo.txt
    ├── mensagem_resgate.txt
    └── simulador.py
```

## 1. Preparar o ambiente (Windows 11)

Abra o PowerShell dentro da pasta do projeto e confira a versão do Python:

```powershell
py -3.13 --version
```

Instale as dependências:

```powershell
py -3.13 -m pip install -r requirements.txt
```

## 2. Ransomware simulado

Para executar a simulação de criptografia:

```powershell
py -3.13 ransomware\simulador.py
```

Na primeira execução, o programa cria uma chave local em `ransomware\chave_teste.key` e gera arquivos `.enc` a partir dos arquivos de teste. Os arquivos originais permanecem intactos.

Para recuperar o arquivo de teste:

```powershell
py -3.13 ransomware\simulador.py --descriptografar
```

A chave gerada é necessária para descriptografar. **Não publique `chave_teste.key`**: ela é ignorada pelo Git por meio do `.gitignore`.

A mensagem fictícia `ransomware/mensagem_resgate.txt` é apenas um artefato didático; não solicita pagamento real.

## 3. Keylogger simulado (janela própria)

Execute:

```powershell
py -3.13 keylogger\simulador.py
```

Digite um texto fictício somente no campo da janela. O programa registra os caracteres digitados nesse campo em `keylogger/registros_teclas.txt`. Use o botão **Encerrar e salvar** para finalizar a sessão.

O simulador não monitora outros aplicativos nem captura as teclas digitadas fora da própria janela.

**Privacidade:** `registros_teclas.txt` é um arquivo local de teste e não deve ser publicado no repositório, pois pode conter o texto digitado durante a demonstração.

## 4. Medidas de prevenção e defesa

Consulte [`defesa/medidas_protecao.md`](defesa/medidas_protecao.md).

Entre as medidas abordadas estão backups offline, proteção de endpoints, atualizações de segurança, princípio do menor privilégio e conscientização dos usuários.

## 5. Evidências

O diretório `evidencias/` contém capturas de tela dos testes realizados:

1. `01-criptografia.png` — execução da criptografia e preservação dos arquivos originais.
2. `02-descriptografia.png` — recuperação do arquivo de teste.
3. `03-keylogger.png` — registro das teclas digitadas no ambiente controlado.

As evidências devem ser revisadas antes da publicação para garantir que não exibam chaves de criptografia, dados pessoais ou conteúdo sensível.

## 6. Resultados dos testes

- **Ransomware simulado:** execução bem-sucedida, com criação de chave e geração de cópia criptografada do arquivo de teste. Os arquivos originais foram preservados.
- **Recuperação:** descriptografia executada com sucesso utilizando a chave gerada durante o teste.
- **Keylogger simulado:** registro das teclas digitadas no ambiente de teste, com geração do arquivo `registros_teclas.txt`. A captura é limitada à janela própria do simulador.
- **Defesas estudadas:** backups offline, proteção de endpoints, atualizações de segurança, princípio do menor privilégio e conscientização dos usuários.

## 7. Conclusão

O laboratório ilustra como a criptografia pode ser abusada para indisponibilizar arquivos e como o registro de entradas pode ameaçar a privacidade. Também demonstra medidas que ajudam a reduzir esses riscos, como backups offline, proteção de endpoints, atualizações, controle de privilégios e conscientização dos usuários.

O projeto foi executado em Windows 11 com Python 3.13.17, e os testes de criptografia, recuperação e registro de teclas foram concluídos com sucesso.
