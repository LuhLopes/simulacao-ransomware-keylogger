"""Demonstração didática e limitada de cifra/recuperação em arquivo temporário.

Requer: python -m pip install cryptography

Salvaguardas:
- cria seu próprio diretório temporário;
- cria e modifica somente um arquivo de teste nesse diretório;
- não percorre diretórios nem acessa arquivos do usuário;
- não persiste, não se oculta e não usa rede;
- mantém a chave apenas na memória e remove a pasta ao terminar.
"""

from pathlib import Path
from tempfile import TemporaryDirectory
from cryptography.fernet import Fernet


def main():
    with TemporaryDirectory(prefix="dio_ransomware_demo_") as temp_dir:
        test_file = Path(temp_dir) / "arquivo_ficticio.txt"
        encrypted_file = Path(temp_dir) / "arquivo_ficticio.txt.demo"
        original_text = "Este é um arquivo fictício para uma demonstração educacional."
        test_file.write_text(original_text, encoding="utf-8")

        key = Fernet.generate_key()
        cipher = Fernet(key)

        encrypted_file.write_bytes(cipher.encrypt(test_file.read_bytes()))
        test_file.unlink()

        print("DEMONSTRAÇÃO EDUCATIVA — nenhum arquivo pessoal foi acessado.")
        print("Mensagem ilustrativa: o arquivo de teste está temporariamente cifrado.")
        print(f"Arquivo de demonstração: {encrypted_file.name}")

        recovered = cipher.decrypt(encrypted_file.read_bytes())
        recovered_file = Path(temp_dir) / "arquivo_recuperado.txt"
        recovered_file.write_bytes(recovered)

        print("Recuperação concluída.")
        print(f"Conteúdo recuperado: {recovered_file.read_text(encoding='utf-8')}")
        print("A pasta temporária será removida automaticamente.")


if __name__ == "__main__":
    main()
