class CodeWriter:
   # responsável por traduzir comandos VM para código Assembly Hack;
   # implementação inicial das operações aritméticas e lógicas.


    def __init__(self, output):
        if hasattr(output, "write"):
            self.output = output
            self.should_close = False
        else:
            self.output = open(output, "w", encoding="utf-8")
            self.should_close = True

        self.label_counter = 0
        self.call_counter = 0
        self.file_name = "Static"
        self.current_function = ""

    def _write(self, code):
        self.output.write(code + "\n")

    def setFileName(self, filename):
        self.file_name = filename.replace("\\", "/").split("/")[-1]

        if self.file_name.endswith(".vm"):
            self.file_name = self.file_name[:-3]

        # Cada arquivo possui seu próprio escopo global.
        self.current_function = ""

    def _unique_label(self, prefix):
        label = f"{prefix}.{self.label_counter}"
        self.label_counter += 1
        return label

    def _scoped_label(self, label):
        if self.current_function:
            return f"{self.current_function}${label}"

        return f"{self.file_name}${label}"

    def writeArithmetic(self, command):
        self._write(f"// {command}")

        if command in ("add", "sub", "and", "or"):
            self._write("@SP")
            self._write("AM=M-1")
            self._write("D=M")
            self._write("A=A-1")

            operations = {
                "add": "M=D+M",
                "sub": "M=M-D",
                "and": "M=D&M",
                "or": "M=D|M"
            }

            self._write(operations[command])

        elif command in ("neg", "not"):
            self._write("@SP")
            self._write("A=M-1")
            self._write("M=-M" if command == "neg" else "M=!M")

        elif command == "eq":
            self._write("@SP")
            self._write("AM=M-1")
            self._write("D=M")
            self._write("A=A-1")
            self._write("D=M-D")

            true_label = self._unique_label("TRUE")
            end_label = self._unique_label("END")

            self._write(f"@{true_label}")
            self._write("D;JEQ")
            self._write("@SP")
            self._write("A=M-1")
            self._write("M=0")
            self._write(f"@{end_label}")
            self._write("0;JMP")
            self._write(f"({true_label})")
            self._write("@SP")
            self._write("A=M-1")
            self._write("M=-1")
            self._write(f"({end_label})")

        elif command in ("gt", "lt"):
            self._write_comparison(command)

        else:
            raise ValueError(
                f"Comando aritmético desconhecido: {command}"
            )

    def _write_comparison(self, command):
        true_label = self._unique_label("TRUE")
        false_label = self._unique_label("FALSE")
        end_label = self._unique_label("END")
        x_negative = self._unique_label("XNEG")
        same_sign = self._unique_label("SAME")

        jump = "JGT" if command == "gt" else "JLT"

        # Retira y da pilha e guarda em R13.
        self._write("@SP")
        self._write("AM=M-1")
        self._write("D=M")
        self._write("@R13")
        self._write("M=D")

        # Verifica o sinal de x.
        self._write("@SP")
        self._write("A=M-1")
        self._write("D=M")
        self._write(f"@{x_negative}")
        self._write("D;JLT")

        # x é positivo ou zero.
        self._write("@R13")
        self._write("D=M")

        if command == "gt":
            self._write(f"@{true_label}")
        else:
            self._write(f"@{false_label}")

        self._write("D;JLT")
        self._write(f"@{same_sign}")
        self._write("0;JMP")

        # x é negativo.
        self._write(f"({x_negative})")
        self._write("@R13")
        self._write("D=M")

        if command == "lt":
            self._write(f"@{true_label}")
        else:
            self._write(f"@{false_label}")

        self._write("D;JGE")
        self._write(f"@{same_sign}")
        self._write("0;JMP")

        # Ambos possuem o mesmo sinal: subtração segura.
        self._write(f"({same_sign})")
        self._write("@SP")
        self._write("A=M-1")
        self._write("D=M")
        self._write("@R13")
        self._write("D=D-M")
        self._write(f"@{true_label}")
        self._write(f"D;{jump}")

        # Resultado falso.
        self._write(f"({false_label})")
        self._write("@SP")
        self._write("A=M-1")
        self._write("M=0")
        self._write(f"@{end_label}")
        self._write("0;JMP")

        # Resultado verdadeiro.
        self._write(f"({true_label})")
        self._write("@SP")
        self._write("A=M-1")
        self._write("M=-1")

        self._write(f"({end_label})")

    def writePush(self, segment, index):
        self._write(f"// push {segment} {index}")

        if segment == "constant":
            self._write(f"@{index}")
            self._write("D=A")

        elif segment in ("local", "argument", "this", "that"):
            base = {
                "local": "LCL",
                "argument": "ARG",
                "this": "THIS",
                "that": "THAT"
            }[segment]

            self._write(f"@{base}")
            self._write("D=M")
            self._write(f"@{index}")
            self._write("A=D+A")
            self._write("D=M")

        elif segment == "temp":
            self._write(f"@{5 + index}")
            self._write("D=M")

        elif segment == "pointer":
            self._write("@THIS" if index == 0 else "@THAT")
            self._write("D=M")

        elif segment == "static":
            self._write(f"@{self.file_name}.{index}")
            self._write("D=M")

        else:
            raise ValueError(f"Segmento inválido: {segment}")

        self._write("@SP")
        self._write("A=M")
        self._write("M=D")
        self._write("@SP")
        self._write("M=M+1")

    def writePop(self, segment, index):
        self._write(f"// pop {segment} {index}")

        if segment in ("local", "argument", "this", "that"):
            base = {
                "local": "LCL",
                "argument": "ARG",
                "this": "THIS",
                "that": "THAT"
            }[segment]

            self._write(f"@{base}")
            self._write("D=M")
            self._write(f"@{index}")
            self._write("D=D+A")
            self._write("@R13")
            self._write("M=D")

        elif segment == "temp":
            self._write(f"@{5 + index}")
            self._write("D=A")
            self._write("@R13")
            self._write("M=D")

        elif segment == "pointer":
            self._write("@THIS" if index == 0 else "@THAT")
            self._write("D=A")
            self._write("@R13")
            self._write("M=D")

        elif segment == "static":
            self._write(f"@{self.file_name}.{index}")
            self._write("D=A")
            self._write("@R13")
            self._write("M=D")

        else:
            raise ValueError(
                f"Segmento inválido para pop: {segment}"
            )

        self._write("@SP")
        self._write("AM=M-1")
        self._write("D=M")
        self._write("@R13")
        self._write("A=M")
        self._write("M=D")

    def writeLabel(self, label):
        self._write(f"// label {label}")
        self._write(f"({self._scoped_label(label)})")

    def writeGoto(self, label):
        self._write(f"// goto {label}")
        self._write(f"@{self._scoped_label(label)}")
        self._write("0;JMP")

    def writeIf(self, label):
        self._write(f"// if-goto {label}")
        self._write("@SP")
        self._write("AM=M-1")
        self._write("D=M")
        self._write(f"@{self._scoped_label(label)}")
        self._write("D;JNE")

    def writeFunction(self, function_name, num_locals):
        self.current_function = function_name

        self._write(f"// function {function_name} {num_locals}")
        self._write(f"({function_name})")

        for _ in range(num_locals):
            self.writePush("constant", 0)

    def writeCall(self, function_name, num_args):
        return_label = self._unique_label(
            f"{self.current_function or self.file_name}$ret"
        )

        self._write(f"// call {function_name} {num_args}")

        # Salva o endereço de retorno.
        self._write(f"@{return_label}")
        self._write("D=A")
        self._push_d()

        # Salva LCL, ARG, THIS e THAT.
        for segment in ("LCL", "ARG", "THIS", "THAT"):
            self._write(f"@{segment}")
            self._write("D=M")
            self._push_d()

        # ARG = SP - 5 - num_args
        self._write("@SP")
        self._write("D=M")
        self._write("@5")
        self._write("D=D-A")
        self._write(f"@{num_args}")
        self._write("D=D-A")
        self._write("@ARG")
        self._write("M=D")

        # LCL = SP
        self._write("@SP")
        self._write("D=M")
        self._write("@LCL")
        self._write("M=D")

        # Salta para a função.
        self._write(f"@{function_name}")
        self._write("0;JMP")
        self._write(f"({return_label})")

    def _push_d(self):
        self._write("@SP")
        self._write("A=M")
        self._write("M=D")
        self._write("@SP")
        self._write("M=M+1")

    def writeReturn(self):
        self._write("// return")

        # FRAME = LCL; RET = *(FRAME - 5)
        self._write("@LCL")
        self._write("D=M")
        self._write("@R13")
        self._write("M=D")

        self._write("@5")
        self._write("A=D-A")
        self._write("D=M")
        self._write("@R14")
        self._write("M=D")

        # *ARG = pop()
        self._write("@SP")
        self._write("AM=M-1")
        self._write("D=M")
        self._write("@ARG")
        self._write("A=M")
        self._write("M=D")

        # SP = ARG + 1
        self._write("@ARG")
        self._write("D=M+1")
        self._write("@SP")
        self._write("M=D")

        # Restaura THAT, THIS, ARG e LCL.
        for segment in ("THAT", "THIS", "ARG", "LCL"):
            self._write("@R13")
            self._write("AM=M-1")
            self._write("D=M")
            self._write(f"@{segment}")
            self._write("M=D")

        # Vai para o endereço de retorno.
        self._write("@R14")
        self._write("A=M")
        self._write("0;JMP")

    def writeInit(self):
        self._write("// Bootstrap")
        self._write("@256")
        self._write("D=A")
        self._write("@SP")
        self._write("M=D")

        self.writeCall("Sys.init", 0)

    def close(self):
        if self.should_close:
            self.output.close()
