"""Demonstração transparente de registro de uma linha digitada voluntariamente.

Não captura teclas globais, não roda em segundo plano e não transmite dados.
O arquivo fica em diretório temporário e é removido ao final.
"""

from pathlib import Path
from tempfile import TemporaryDirectory


def main():
    print("Demonstração de entrada voluntária.")
    print("Digite apenas uma frase fictícia de teste; não use senhas ou dados pessoais.")
    typed_text = input("Frase de teste: ")

    with TemporaryDirectory(prefix="dio_input_demo_") as temp_dir:
        log_file = Path(temp_dir) / "entrada_voluntaria.txt"
        log_file.write_text(typed_text + "\n", encoding="utf-8")
        print(f"Uma linha de texto foi registrada em: {log_file.name}")
        print("Nenhuma outra aplicação ou tecla foi monitorada.")
        print("O arquivo temporário será removido ao final.")


if __name__ == "__main__":
    main()
