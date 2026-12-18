# Reflexao sobre Defesa e Prevencao contra Malwares

Este documento complementa os scripts de simulacao deste repositorio. O objetivo e olhar para o outro lado: **como organizacoes e usuarios se defendem** de ransomwares e keyloggers.

> Todo o conteudo parte de um ambiente controlado e de scripts didaticos. Nada aqui deve ser usado contra sistemas de terceiros.

## 1. Como os ataques funcionam (visao geral)

### Ransomware

1. **Acesso inicial** - phishing, RDP exposto, credenciais vazadas ou vulnerabilidade nao corrigida.
2. **Execucao e persistencia** - o codigo roda e cria mecanismos para sobreviver a reinicios.
3. **Reconhecimento** - mapeia arquivos, backups e compartilhamentos de rede.
4. **Criptografia** - cifra arquivos em massa e remove copias de sombra.
5. **Extorsao** - nota de resgate, prazo e ameaca de vazamento (dupla extorsao).

### Keylogger

1. **Execucao** - geralmente vem junto de um programa "gratuito", anexo ou macro.
2. **Hook de teclado** - registra as teclas antes que cheguem ao aplicativo.
3. **Persistencia** - reinicia com o sistema.
4. **Coleta e exfiltracao** - grava em arquivo e envia por e-mail, HTTP ou C2.

No nosso exercicio, o ransomware fica limitado a `testefiles/` (projeto MALWARE) e o keylogger e visivel e local (projeto KEYLLOGER-teste) - justamente para mostrar as etapas sem criar risco real.

## 2. Defesa contra ransomware

### 2.1 Backup (a defesa mais importante)

- Regra **3-2-1**: 3 copias, 2 midias diferentes, 1 fora do local.
- Pelo menos uma copia **offline** ou **imutavel** (WORM, object lock).
- Testar a restauracao periodicamente - backup que nunca foi restaurado nao e backup.

### 2.2 Atualizacoes e gestao de vulnerabilidades

- Patch management para sistema operacional, aplicativos e firmware.
- Inventario de ativos e priorizacao por criticidade (CVSS + exposicao).
- Remover servicos expostos desnecessarios (ex.: RDP aberto na internet).

### 2.3 Antivirus / EDR

- Assinaturas ajudam, mas a **deteccao comportamental** e o diferencial:
  - muitos arquivos renomeados/escritos em pouco tempo;
  - uso anormal de CPU e disco;
  - processos apagando copias de sombra (`vssadmin delete shadows`);
  - binarios recem-baixados executando scripts.
- EDR com isolamento automatico de host e resposta remota.

### 2.4 Menor privilegio e segmentacao

- Usuarios comuns nao instalam software nem acessam servidores de arquivos criticos.
- Segmentacao de rede limita o movimento lateral.
- Contas de servico com permissoes minimas.

### 2.5 Protecao de acesso remoto

- RDP atras de VPN, com MFA e restricao de IP.
- Nunca expor RDP diretamente a internet.
- Monitorar tentativas de login falhas e horarios anomalos.

### 2.6 E-mail e navegacao

- Filtro antiphishing/antispam e analise de anexos em sandbox.
- Bloquear macros do Office por padrao.
- Treinar usuarios para nao abrir anexos inesperados.

### 2.7 Application allowlisting

- So executar binarios aprovados (WDAC/AppLocker no Windows).
- Bloqueia muitos malwares mesmo sem assinatura conhecida.

### 2.8 Monitoramento e deteccao

- **Canary files**: arquivos-isca espalhados; se forem alterados, e sinal de criptografia em massa.
- Alertas para criacao em massa de arquivos com novas extensoes.
- Sysmon + SIEM correlacionando eventos.
- Monitorar integridade de backups.

### 2.9 Resposta a incidentes

1. Isolar a maquina da rede (sem desligar, para preservar a memoria).
2. Acionar o time de resposta e preservar evidencias.
3. Identificar escopo e vetor de entrada.
4. Restaurar a partir de backup confiavel.
5. **Nao pagar o resgate** - nao garante recuperacao e financia o crime.
6. Comunicar conforme a LGPD quando houver dados pessoais afetados.

## 3. Defesa contra keyloggers

### 3.1 Deteccao

- EDR observa **hooks de teclado** (`SetWindowsHookEx` no Windows) e drivers suspeitos.
- Processos desconhecidos em inicializacao automatica.
- Conexoes de rede de aplicativos que nao deveriam se comunicar (especialmente SMTP).
- Arquivos de log crescendo em locais incomuns.
- Integridade de arquivos e comparacao com baseline.

### 3.2 Controle de saida (egress)

- Firewall de saida liberando apenas destinos necessarios.
- Bloquear SMTP direto (portas 25/465/587) de estacoes de trabalho - keyloggers simples costumam usar e-mail.
- Proxy com inspecao e registro de conexoes.
- Monitorar DNS incomum.

### 3.3 Protecao de credenciais

- **Gerenciadores de senha**: preenchem sem digitar, o keylogger nao captura.
- **MFA resistente a phishing** (FIDO2/chaves fisicas).
- Teclado virtual em bancos (mitiga captura simples, nao ataques sofisticados).
- Nunca reutilizar senhas; rotacao apos suspeita de comprometimento.

### 3.4 Prevencao de execucao

- Nao instalar programas de fontes duvidosas.
- Application allowlisting.
- Sandbox para abrir arquivos suspeitos.
- Permissoes restritas de usuario (instalacao exige admin).

### 3.5 Sandboxing e analise

- VM com snapshot, rede host-only/sem rede e ferramentas de monitoramento.
- Process Monitor, Process Explorer, Wireshark, Autoruns.
- Servicos de analise (ex.: Any.Run, Hybrid Analysis) para arquivos suspeitos.

## 4. Conscientizacao do usuario

Tecnologia sozinha nao resolve. Pessoas sao alvo e tambem a primeira linha de defesa:

- Treinamentos periodicos e curtos, com exemplos reais.
- Simulacoes de phishing (com metricas e feedback, nao punicao).
- Canal facil para reportar e-mail ou comportamento suspeito.
- Cultura sem culpa: quem reporta rapido reduz o dano.
- Politica clara de uso de dispositivos e dados.

## 5. Mapeamento MITRE ATT&CK

| Tatica | Tecnica | ID | No projeto | Como detectar |
|---|---|---|---|---|
| Impact | Data Encrypted for Impact | T1486 | `ransomware.py` (projeto MALWARE) | Criacao em massa de `.enc`, nota de resgate, canary files |
| Collection | Input Capture: Keylogging | T1056.001 | `keylogger.py` (projeto KEYLLOGER-teste) | Hooks de teclado, EDR, processos suspeitos |
| Exfiltration | Exfiltration Over C2 Channel | T1041 | Nao implementado (por etica) | Trafego de saida anomalo, firewall de egress |
| Exfiltration | Exfiltration Over Alternative Protocol | T1048 | Nao implementado (por etica) | SMTP/DNS incomuns a partir de estacoes |
| Persistence | Boot or Logon Autostart Execution | T1547 | Nao implementado | Autoruns, monitoramento de registro |
| Initial Access | Phishing | T1566 | Contexto teorico | Filtros de e-mail, treinamento |

## 6. Checklist rapido de defesa

- [ ] Backups 3-2-1 testados, com uma copia offline/imutavel
- [ ] Sistema e aplicativos atualizados
- [ ] Antivirus/EDR ativo com protecao comportamental
- [ ] MFA em contas criticas e acesso remoto
- [ ] RDP nao exposto a internet
- [ ] Segmentacao de rede e menor privilegio
- [ ] Firewall de saida com SMTP direto bloqueado
- [ ] Application allowlisting quando possivel
- [ ] Canary files e alertas de criptografia em massa
- [ ] Plano de resposta a incidentes revisado
- [ ] Treinamento e simulacao de phishing periodicos

## 7. Conclusao

Simular o ataque em ambiente controlado deixa claro que:

- o ransomware depende de **acesso** (falha tecnica ou humana) e de **backups frageis** para causar dano;
- o keylogger explora a **confianca do usuario** e a **falta de controle de saida** da rede;
- defesa em profundidade - backup, atualizacao, EDR, segmentacao, MFA, firewall de saida e conscientizacao - reduz drasticamente o risco;
- entender as tecnicas e o que permite detecta-las.

O maior aprendizado do exercicio nao e o codigo do ataque, e sim o quanto cada camada de defesa importa.
