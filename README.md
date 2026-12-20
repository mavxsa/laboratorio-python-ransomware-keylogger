# Laboratório Python — Simulação de Ransomware e Keylogger

## Sobre o projeto

Este projeto foi desenvolvido como parte de um desafio prático da DIO, com o objetivo de explorar conceitos relacionados à segurança da informação por meio da implementação de simuladores de ransomware e keylogger utilizando Python.

O laboratório apresenta, de maneira controlada, duas técnicas frequentemente associadas a atividades maliciosas: a criptografia de arquivos para simular a indisponibilidade de dados e o registro de entradas do teclado para demonstrar riscos à privacidade das informações.

Além da implementação técnica, o projeto aborda mecanismos de prevenção, proteção e recuperação diante dessas ameaças.

## Objetivos

- Compreender o funcionamento básico de mecanismos de criptografia de arquivos.
- Demonstrar o processo de criptografia e recuperação de dados.
- Entender como o registro de entradas do teclado pode representar um risco à privacidade.
- Explorar bibliotecas e recursos da linguagem Python.
- Identificar medidas de proteção contra ameaças relacionadas a ransomware e keyloggers.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python 3.13.17 | Desenvolvimento dos simuladores |
| Cryptography | Criptografia e descriptografia de arquivos |
| Tkinter | Interface gráfica do simulador de teclado |
| PowerShell | Execução e validação dos testes |
| Windows 11 | Ambiente de desenvolvimento e testes |

## Desenvolvimento

### 1. Simulador de Ransomware

O primeiro componente reproduz, em ambiente controlado, o princípio de funcionamento de um ransomware por meio da criptografia de arquivos.

A implementação utiliza a biblioteca `cryptography`, com o mecanismo Fernet, para gerar uma chave de teste e produzir cópias criptografadas dos arquivos selecionados.

O simulador também possui uma função de descriptografia, permitindo recuperar o conteúdo utilizando a chave correspondente.

**Características da implementação:**

- Geração local de uma chave de criptografia.
- Criação de cópias criptografadas com extensão `.enc`.
- Recuperação dos arquivos por meio da chave gerada.
- Preservação dos arquivos originais durante todo o processo.

O objetivo é demonstrar os impactos da criptografia sobre a disponibilidade dos dados e a importância de mecanismos confiáveis de recuperação.

### 2. Simulador de Keylogger

O segundo componente demonstra o conceito de captura de entradas do teclado.

Desenvolvido em Python com a biblioteca Tkinter, o simulador utiliza uma interface gráfica própria na qual o usuário pode digitar um texto de teste.

As teclas digitadas no campo de texto são registradas em um arquivo local, permitindo observar como informações inseridas em um ambiente podem ser armazenadas e posteriormente analisadas.

**Características da implementação:**

- Interface gráfica para interação com o usuário.
- Registro de caracteres e teclas especiais.
- Armazenamento local dos registros.
- Encerramento controlado da sessão.

A implementação é intencionalmente limitada à própria janela, sem monitoramento global do teclado ou captura de informações de outros aplicativos.

## Resultados obtidos

Os testes realizados demonstraram o funcionamento esperado dos dois simuladores.

**Ransomware:** foi possível gerar uma chave de teste, criptografar uma cópia do arquivo de exemplo e preservar o conteúdo original.

**Descriptografia:** o processo de recuperação foi concluído com sucesso utilizando a chave gerada durante a simulação.

**Keylogger:** o simulador registrou corretamente as teclas digitadas na interface própria, incluindo caracteres, espaços e teclas especiais.

Os resultados confirmaram a execução dos mecanismos implementados e permitiram observar, na prática, conceitos importantes relacionados à segurança da informação.

## Evidências dos testes

As capturas de tela abaixo documentam os resultados obtidos durante a execução do laboratório.

- **01 — Criptografia:** demonstra a geração da cópia criptografada e a preservação dos arquivos originais.
- **02 — Descriptografia:** apresenta a recuperação do arquivo de teste.
- **03 — Keylogger:** demonstra o registro das teclas digitadas no ambiente controlado.

As evidências estão disponíveis no diretório `evidencias/` deste repositório.

## Medidas de prevenção e segurança

A análise das técnicas simuladas permite destacar algumas medidas importantes para reduzir os riscos associados a essas ameaças:

- **Backups periódicos:** manter cópias de segurança, preferencialmente offline ou isoladas da rede principal.
- **Proteção de endpoints:** utilizar soluções de segurança capazes de identificar comportamentos suspeitos.
- **Atualizações:** manter sistemas operacionais e aplicações atualizados.
- **Princípio do menor privilégio:** limitar permissões de usuários e aplicações ao mínimo necessário.
- **Conscientização:** orientar usuários sobre phishing, arquivos suspeitos e práticas seguras de navegação.
- **Monitoramento:** acompanhar atividades incomuns e possíveis alterações não autorizadas em arquivos.

As medidas complementares estão documentadas em `defesa/medidas_protecao.md`.

## Limites de segurança do laboratório

Este projeto foi desenvolvido exclusivamente para demonstração técnica em ambiente local e controlado.

Os simuladores possuem limitações intencionais:

- O ransomware atua somente sobre os arquivos de teste `.txt`, criando cópias criptografadas sem modificar ou excluir os originais.
- O keylogger registra exclusivamente as teclas digitadas na janela própria do programa.
- Não existem mecanismos de ocultação, persistência, captura global de teclado ou envio de informações para terceiros.

Essas restrições mantêm os testes isolados e permitem estudar os conceitos sem comprometer outros arquivos, aplicações ou usuários.

## Conclusão

O desenvolvimento deste laboratório proporcionou uma experiência prática com Python aplicada à segurança da informação.

A implementação dos simuladores permitiu compreender melhor os princípios de criptografia, recuperação de dados e registro de entradas, além de evidenciar os riscos que essas técnicas podem representar quando utilizadas de forma maliciosa.

O projeto também reforçou a importância de estratégias preventivas, proteção de dados e mecanismos de resposta a incidentes.

Mais do que implementar ferramentas, a atividade permitiu relacionar conceitos técnicos com situações reais de segurança cibernética.

---

**Projeto desenvolvido como parte dos desafios práticos da DIO.**
