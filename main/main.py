
import sys
from pathlib import Path

from parser.parser import Parser
from codewriter.codewriter import CodeWriter


def translate_commands(parser, writer):
    while parser.hasMoreCommands():
        parser.advance()
        command_type = parser.commandType()

        if command_type == "C_ARITHMETIC":
            writer.writeArithmetic(parser.arg1())

        elif command_type == "C_PUSH":
            writer.writePush(parser.arg1(), parser.arg2())

        elif command_type == "C_POP":
            writer.writePop(parser.arg1(), parser.arg2())

        elif command_type == "C_LABEL":
            writer.writeLabel(parser.arg1())

        elif command_type == "C_GOTO":
            writer.writeGoto(parser.arg1())

        elif command_type == "C_IF":
            writer.writeIf(parser.arg1())

        elif command_type == "C_FUNCTION":
            writer.writeFunction(parser.arg1(), parser.arg2())

        elif command_type == "C_CALL":
            writer.writeCall(parser.arg1(), parser.arg2())

        elif command_type == "C_RETURN":
            writer.writeReturn()


def translate_file(input_file):
    input_path = Path(input_file)

    if not input_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {input_path}")

    if input_path.suffix.lower() != ".vm":
        raise ValueError("O arquivo informado deve ter extensão .vm")

    output_path = input_path.with_suffix(".asm")
    parser = Parser(str(input_path))
    writer = CodeWriter(str(output_path))

    try:
        writer.setFileName(input_path.name)
        translate_commands(parser, writer)
    finally:
        writer.close()

    print(f"Tradução concluída: {output_path}")


def translate_directory(input_directory):
    directory = Path(input_directory)

    if not directory.is_dir():
        raise NotADirectoryError(f"Diretório não encontrado: {directory}")

    vm_files = sorted(directory.glob("*.vm"))

    if not vm_files:
        raise ValueError("O diretório não contém arquivos .vm")

    output_path = directory / f"{directory.name}.asm"
    writer = CodeWriter(str(output_path))

    try:
        # O Bootstrap é usado quando existe Sys.vm.
        if any(file.name == "Sys.vm" for file in vm_files):
            writer.writeInit()

        for vm_file in vm_files:
            writer.setFileName(vm_file.name)
            parser = Parser(str(vm_file))
            translate_commands(parser, writer)

    finally:
        writer.close()

    print(f"Tradução concluída: {output_path}")


def main():
    if len(sys.argv) != 2:
        print("Uso: py -m main.main caminho/arquivo.vm ou caminho/pasta")
        sys.exit(1)

    input_path = Path(sys.argv[1])

    try:
        if input_path.is_dir():
            translate_directory(input_path)
        else:
            translate_file(input_path)

    except (FileNotFoundError, NotADirectoryError, ValueError) as error:
        print(f"Erro: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
