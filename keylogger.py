#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Keylogger SIMULADO (demonstracao transparente)
==============================================

Demonstra o conceito de captura de teclas de forma etica e visivel:

- Exibe no console cada tecla capturada;
- Grava tudo em logs/keys_demo.txt (dentro do projeto);
- Encerra sozinho apos N segundos (padrao: 30) ou com F12 / Ctrl+C;
- Nao roda escondido, nao inicia com o sistema, nao envia nada pela rede.

A versao "furtiva" com envio automatico por e-mail NAO foi implementada de
proposito. O documento docs/defesa.md explica como essas caracteristicas sao
detectadas e bloqueadas na vida real.

Use apenas na sua propria maquina e com consentimento de quem for usa-la.
"""

import argparse
import sys
from datetime import datetime
from pathlib import Path

try:
    from pynput import keyboard
except ImportError:
    sys.exit("Dependencia ausente. Execute: pip install pynput")

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "keys_demo.txt"
TECLA_DE_PARADA = keyboard.Key.f12

BANNER = """
============================================================
  KEYLOGGER SIMULADO - DEMONSTRACAO VISIVEL E ETICA
============================================================
  - Tudo o que for capturado aparece no console
  - O log fica em logs/keys_demo.txt
  - Pare com F12 (ou Ctrl+C)
  - Use apenas na sua propria maquina
============================================================
"""


def formatar_tecla(tecla) -> str:
    """Converte a tecla recebida em um texto legivel."""
    if isinstance(tecla, keyboard.KeyCode):
        if tecla.char is not None:
            return tecla.char
        return "[tecla-sem-caractere]"
    return f"[{getattr(tecla, 'name', str(tecla))}]"


def registrar(tecla):
    """Callback chamado a cada tecla pressionada."""
    if tecla == TECLA_DE_PARADA:
        print("\n[F12] Captura encerrada pelo usuario.")
        return False

    texto = formatar_tecla(tecla)
    linha = f"{datetime.now():%Y-%m-%d %H:%M:%S.%f}  {texto}"
    print(f"  capturado: {texto}", flush=True)

    with LOG_FILE.open("a", encoding="utf-8") as arquivo:
        arquivo.write(linha + "\n")
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Keylogger simulado (educacional)")
    parser.add_argument(
        "--duration",
        type=int,
        default=30,
        help="duracao da captura em segundos (padrao: 30)",
    )
    parser.add_argument(
        "--yes",
        action="store_true",
        help="nao pedir confirmacao",
    )
    args = parser.parse_args()

    print(BANNER)

    if args.duration <= 0:
        sys.exit("[erro] A duracao deve ser maior que zero.")

    if not args.yes:
        resposta = input(
            f'Iniciar captura por {args.duration}s na sua maquina? Digite "SIM": '
        )
        if resposta.strip().upper() != "SIM":
            print("[i] Cancelado.")
            return

    LOG_DIR.mkdir(exist_ok=True)
    cabecalho = f"\n===== Sessao iniciada em {datetime.now():%Y-%m-%d %H:%M:%S} =====\n"
    with LOG_FILE.open("a", encoding="utf-8") as arquivo:
        arquivo.write(cabecalho)

    print(f"[i] Gravando em: {LOG_FILE}")
    print(f"[i] Duracao: {args.duration}s. Pressione F12 para parar antes.\n")

    listener = keyboard.Listener(on_press=registrar)
    listener.start()
    try:
        listener.join(timeout=args.duration)
    except KeyboardInterrupt:
        print("\n[Ctrl+C] Captura interrompida.")
    finally:
        listener.stop()

    print(f"\n[i] Sessao encerrada. Registros em: {LOG_FILE}")


if __name__ == "__main__":
    main()
