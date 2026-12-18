# Estudo de Malwares: Ransomware e Keylogger

> **Tipo de entrega:** estudo técnico com demonstrações didáticas e limitadas.  
> **Escopo:** arquivos temporários criados pelo próprio script e texto digitado voluntariamente no terminal.  
> **Não é malware:** os exemplos não possuem furtividade, persistência, propagação, execução automática, captura global de teclado ou envio de dados pela rede.

## 1. Objetivo

Este projeto apresenta o funcionamento geral de ransomware e keyloggers, seus riscos e medidas de defesa. Inclui duas demonstrações controladas em Python para apoiar o aprendizado:

- Um simulador que cria um arquivo de teste temporário, cifra seu conteúdo com Fernet, demonstra uma mensagem educativa e recupera o conteúdo usando a chave mantida somente na memória.
- Um exercício de registro de texto digitado voluntariamente pelo próprio participante no terminal. Ele não intercepta teclas de outros programas nem funciona em segundo plano.

## 2. Estrutura

```text
simulacao-ransomware-keylogger/
├── README.md
├── requirements.txt
├── docs/
│   ├── ransomware.md
│   ├── keylogger.md
│   └── defesas.md
├── scripts/
│   ├── simulador_ransomware.py
│   └── captura_voluntaria_demo.py
└── images/
    └── (opcional, sem capturas de tela neste estudo)
```

## 3. Requisitos

- Python 3.9 ou superior;
- biblioteca `cryptography` para a demonstração de criptografia.

Recomenda-se usar um ambiente virtual antes de instalar a dependência:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

## 4. Como executar

### Simulador de ransomware

```bash
python scripts/simulador_ransomware.py
```

O programa cria uma pasta temporária exclusiva, grava um arquivo fictício, cifra o conteúdo, mostra uma mensagem educativa e recupera o texto original. A pasta temporária é removida automaticamente ao final. A chave é gerada durante a execução e permanece apenas na memória.

### Demonstração de entrada voluntária

```bash
python scripts/captura_voluntaria_demo.py
```

Digite uma frase de teste no próprio terminal e pressione Enter. O texto será gravado em um arquivo temporário dentro de uma pasta criada pelo programa. O arquivo é removido ao final. Não há captura global de teclas, execução oculta ou transmissão de dados.

## 5. Análise dos conceitos

- [Ransomware](docs/ransomware.md)
- [Keylogger](docs/keylogger.md)
- [Defesas e prevenção](docs/defesas.md)

## 6. Limitações e integridade

As demonstrações são intencionalmente restritas e não reproduzem todas as capacidades de um malware real. O simulador de ransomware não percorre diretórios, não seleciona arquivos do usuário, não persiste no sistema e não se comunica com terceiros. A demonstração de keylogger registra somente uma linha inserida voluntariamente no terminal.

Nenhum teste em sistemas de terceiros foi realizado. Não há resultados de laboratório ou capturas de tela declarados como reais neste repositório.

## 7. Conclusão

Ransomware ameaça a disponibilidade e, em muitos casos, a confidencialidade dos dados. Keyloggers podem comprometer credenciais e informações digitadas. A prevenção depende de camadas de segurança: atualizações, proteção de endpoint, menor privilégio, backups isolados, autenticação multifator, monitoramento e conscientização.

## 8. Referências

- [CISA — StopRansomware](https://www.cisa.gov/stopransomware)
- [MITRE ATT&CK — Data Encrypted for Impact (T1486)](https://attack.mitre.org/techniques/T1486/)
- [MITRE ATT&CK — Input Capture: Keylogging (T1056.001)](https://attack.mitre.org/techniques/T1056/001/)
- [Python — tempfile](https://docs.python.org/3/library/tempfile.html)
- [Python Cryptography — Fernet](https://cryptography.io/en/latest/fernet/)

---
**Nota:** este repositório contém apenas demonstrações didáticas e limitadas, sem furtividade, persistência ou exfiltração de dados.
