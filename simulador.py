from pathlib import Path
import argparse
from cryptography.fernet import Fernet, InvalidToken

BASE = Path(__file__).resolve().parent
TEST_DIR = BASE / "arquivos_teste"
KEY_FILE = BASE / "chave_teste.key"


def obter_cifra():
    if not KEY_FILE.exists():
        KEY_FILE.write_bytes(Fernet.generate_key())
        print(f"[+] Chave de teste criada em: {KEY_FILE}")
    return Fernet(KEY_FILE.read_bytes())


def criptografar():
    cifra = obter_cifra()
    arquivos = list(TEST_DIR.glob("*.txt"))
    if not arquivos:
        print("[-] Nenhum .txt encontrado na pasta de testes.")
        return
    for arquivo in arquivos:
        destino = arquivo.with_suffix(arquivo.suffix + ".enc")
        destino.write_bytes(cifra.encrypt(arquivo.read_bytes()))
        print(f"[+] Cópia criptografada criada: {destino.name}")
    print("[i] Os arquivos originais foram preservados.")


def descriptografar():
    if not KEY_FILE.exists():
        print("[-] Chave não encontrada. Não é possível recuperar as cópias.")
        return
    cifra = obter_cifra()
    arquivos = list(TEST_DIR.glob("*.txt.enc"))
    if not arquivos:
        print("[-] Nenhuma cópia .txt.enc encontrada.")
        return
    for arquivo in arquivos:
        try:
            dados = cifra.decrypt(arquivo.read_bytes())
            destino = arquivo.with_suffix("")  # remove apenas .enc
            destino.write_bytes(dados)
            print(f"[+] Arquivo recuperado: {destino.name}")
        except InvalidToken:
            print(f"[-] Chave inválida para: {arquivo.name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Simulação segura: cria cópias .enc e preserva os originais."
    )
    parser.add_argument(
        "--descriptografar", action="store_true",
        help="recupera as cópias .enc usando a chave local"
    )
    args = parser.parse_args()
    TEST_DIR.mkdir(parents=True, exist_ok=True)
    if args.descriptografar:
        descriptografar()
    else:
        criptografar()
