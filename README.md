# Simulação de Ransomware em Python (com reflexão sobre defesa)

> ⚠️ **Projeto exclusivamente educacional.**
> Os scripts deste repositório foram criados para um desafio de cibersegurança e rodam apenas em ambiente controlado, sobre arquivos de teste. Não há persistência, propagação, ofuscação, evasão ou envio de dados pela rede. **Usar estas técnicas contra sistemas de terceiros é crime** (no Brasil, entre outras normas, a Lei nº 12.737/2012). O objetivo é entender o ataque para construir defesas melhores.

## 📌 Sobre o projeto

Este repositório reúne a parte de **ransomware simulado** e a **reflexão sobre defesa** de um desafio prático de cibersegurança. A parte de keylogger foi separada em um projeto próprio, na pasta irmã `KEYLLOGER-teste` (adicione aqui o link do repositório quando publicar).

| Parte | Entrega | Onde está |
|---|---|---|
| 1 | Ransomware simulado (criptografa, descriptografa e gera nota de resgate) | [`ransomware.py`](ransomware.py) |
| 2 | Keylogger simulado (captura de teclas visível e local) | projeto separado `KEYLLOGER-teste` |
| 3 | Reflexão sobre defesa e prevenção | [`docs/defesa.md`](docs/defesa.md) |

## 🎯 Objetivos de aprendizagem

- Compreender o funcionamento prático de ransomware e keylogger;
- Identificar como esses malwares exploram vulnerabilidades técnicas e brechas humanas;
- Programar scripts simples em Python simulando ataques reais em ambiente controlado;
- Refletir sobre estratégias de defesa e prevenção contra malwares;
- Documentar os experimentos e utilizar o GitHub como portfólio técnico.

## 🗂️ Estrutura do repositório

```text
.
├── ransomware.py          # criptografa e descriptografa os arquivos de teste
├── testefiles/            # sandbox do exercício
│   ├── senhas.txt
│   └── arquivosconfidenciais/
│       ├── anotacoes.md
│       ├── clientes.csv
│       ├── dados.json
│       └── relatorio.txt
├── docs/
│   └── defesa.md          # prevenção, detecção e resposta
├── images/                # capturas de tela
├── requirements.txt
└── README.md
```

## ✅ Pré-requisitos

- Python 3.10 ou superior
- pip

```bash
python -m venv .venv
```

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

## 🔐 Ransomware simulado

### Como funciona

1. Lista os arquivos-alvo em `testefiles/` (recursivamente): `.txt`, `.csv`, `.md`, `.json` e `.log`;
2. Gera uma chave **Fernet** (AES-128-CBC + HMAC-SHA256) e a salva em `key.key` — **somente para permitir a restauração neste exercício**;
3. Criptografa cada arquivo e adiciona a extensão `.enc`;
4. Cria a nota de resgate `testefiles/LEIA_ISSO.txt`.

### Travas de segurança

- A pasta afetada é **fixa e validada**: o script aborta se `testefiles/` estiver fora do projeto;
- Sem persistência, propagação, desligamento de antivírus ou exclusão de backups;
- A chave fica local — em um ataque real, ela nunca ficaria na máquina da vítima;
- O script pede confirmação (`SIM`) antes de executar.

### Executando

```bash
python ransomware.py
```

Saída real do teste:

```text
[i] 5 arquivo(s) serao criptografados:
    - testefiles\arquivosconfidenciais\anotacoes.md
    - testefiles\arquivosconfidenciais\clientes.csv
    - testefiles\arquivosconfidenciais\dados.json
    - testefiles\arquivosconfidenciais\relatorio.txt
    - testefiles\senhas.txt
...
[!] 5 arquivo(s) criptografado(s).
[!] Nota de resgate criada em: testefiles\LEIA_ISSO.txt
```

Para automatizar sem a pergunta de confirmação: `python ransomware.py --yes`.

### Restaurando

```bash
python ransomware.py --decrypt
```

```text
    [ok] anotacoes.md.enc -> anotacoes.md
    [ok] clientes.csv.enc -> clientes.csv
    [ok] dados.json.enc -> dados.json
    [ok] relatorio.txt.enc -> relatorio.txt
    [ok] senhas.txt.enc -> senhas.txt
[i] Nota de resgate removida.

[+] 5 de 5 arquivo(s) restaurado(s).
```

> Em um cenário real não haveria chave local: a recuperação dependeria de backup. É exatamente por isso que backup offline é a defesa mais importante contra ransomware.

## 🛡️ Reflexão sobre defesa

O documento [`docs/defesa.md`](docs/defesa.md) cobre:

- cadeia de ataque de ransomware e keylogger;
- backup 3-2-1, atualizações, EDR, menor privilégio, segmentação e proteção de RDP;
- detecção de keyloggers, controle de saída (egress), MFA e gerenciadores de senha;
- sandboxing e análise segura;
- conscientização do usuário;
- mapeamento das técnicas no **MITRE ATT&CK**;
- checklist rápido de defesa.

Resumo em uma frase: **backup offline + atualização + EDR + menor privilégio + firewall de saída + conscientização** cobrem a maior parte do risco.

## 🖼️ Capturas de tela

Sugestão de registros para a pasta `images/`:

| Arquivo | Conteúdo |
|---|---|
| `01-ransomware-antes.png` | pasta `testefiles` antes da execução |
| `02-ransomware-execucao.png` | saída do `ransomware.py` |
| `03-ransomware-nota.png` | conteúdo do `LEIA_ISSO.txt` |
| `04-ransomware-restaurado.png` | saída do `ransomware.py --decrypt` |

> As capturas do keylogger ficam em `../KEYLLOGER-teste/images/`.

## 🧪 Resultados dos testes

| Teste | Resultado |
|---|---|
| Criptografia dos 5 arquivos de teste (4 amostras + `senhas.txt`) | ✅ |
| Criação da nota de resgate | ✅ |
| Descriptografia e restauração dos nomes originais | ✅ 5/5 |
| Remoção da nota após a restauração | ✅ |

> Execute o script na sua máquina e adicione suas próprias capturas de tela em `images/`.

## 🚀 Publicando no GitHub

O repositório já está inicializado e com commit na branch `main`. Falta apenas apontar o remoto e enviar:

```bash
git remote add origin https://github.com/SEU-USUARIO/SEU-REPO.git
git push -u origin main
```

O `.gitignore` já exclui a chave local (`key.key`) e os artefatos `.enc`, mantendo o repositório limpo e seguro.

## ⚖️ Ética e legalidade

- Execute apenas em máquinas próprias ou com autorização formal;
- Não adapte estes scripts para atingir terceiros;
- Ransomware e keylogger reais são crime; o conhecimento aqui é defensivo;
- Se você encontrar um malware real, não execute: isole, reporte e preserve evidências.

## 📚 Referências

- [MITRE ATT&CK — T1486: Data Encrypted for Impact](https://attack.mitre.org/techniques/T1486/)
- [MITRE ATT&CK — T1056.001: Keylogging](https://attack.mitre.org/techniques/T1056/001/)
- [CISA — StopRansomware](https://www.cisa.gov/stopransomware)
- [No More Ransom](https://www.nomoreransom.org/)
- [Documentação do pacote cryptography](https://cryptography.io/)
