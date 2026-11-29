
class Parser:

    ARITHMETIC_COMMANDS = {
        "add", "sub", "neg", "eq", "gt",
        "lt", "and", "or", "not"
    }

    MEMORY_SEGMENTS = {
        "constant", "local", "argument", "this",
        "that", "temp", "pointer", "static"
    }

    def __init__(self, filename):
        self.commands = []
        self.index = -1
        self.tokens = []
        self.line_number = None

        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.split("//")[0].strip()

                if line:
                    self.commands.append({
                        "tokens": line.split(),
                        "line": line_number
                    })

    def hasMoreCommands(self):
        return self.index + 1 < len(self.commands)

    def advance(self):
        if not self.hasMoreCommands():
            raise StopIteration("Não existem mais comandos.")

        self.index += 1
        current = self.commands[self.index]
        self.tokens = current["tokens"]
        self.line_number = current["line"]

    def commandType(self):
        if not self.tokens:
            raise ValueError("Nenhum comando selecionado.")

        command = self.tokens[0]

        if command in self.ARITHMETIC_COMMANDS:
            if len(self.tokens) != 1:
                raise ValueError(f"Comando inválido na linha {self.line_number}.")
            return "C_ARITHMETIC"

        if command in ("push", "pop"):
            if len(self.tokens) != 3:
                raise ValueError(f"Comando inválido na linha {self.line_number}.")

            segment = self.tokens[1]

            if segment not in self.MEMORY_SEGMENTS:
                raise ValueError(f"Segmento inválido: {segment}")

            if command == "pop" and segment == "constant":
                raise ValueError("Não é permitido pop constant.")

            self.arg2()
            return "C_PUSH" if command == "push" else "C_POP"

        if command in ("label", "goto", "if-goto"):
            if len(self.tokens) != 2:
                raise ValueError(f"Comando inválido na linha {self.line_number}.")

            return {
                "label": "C_LABEL",
                "goto": "C_GOTO",
                "if-goto": "C_IF"
            }[command]

        if command in ("function", "call"):
            if len(self.tokens) != 3:
                raise ValueError(f"Comando inválido na linha {self.line_number}.")

            self.arg2()
            return "C_FUNCTION" if command == "function" else "C_CALL"

        if command == "return":
            if len(self.tokens) != 1:
                raise ValueError(f"Comando inválido na linha {self.line_number}.")
            return "C_RETURN"

        raise ValueError(
            f"Comando desconhecido na linha {self.line_number}: {command}"
        )

    def arg1(self):
        command_type = self.commandType()

        if command_type == "C_RETURN":
            raise ValueError("arg1() não pode ser chamado com return.")

        if command_type == "C_ARITHMETIC":
            return self.tokens[0]

        return self.tokens[1]

    def arg2(self):
        command = self.tokens[0]

        if command in ("push", "pop"):
            if len(self.tokens) != 3:
                raise ValueError("Comando push/pop inválido.")
            value = self.tokens[2]

        elif command in ("function", "call"):
            if len(self.tokens) != 3:
                raise ValueError("Comando function/call inválido.")
            value = self.tokens[2]

        else:
            raise ValueError(
                "arg2() só pode ser usado com push, pop, function ou call."
            )

        try:
            index = int(value)
        except ValueError:
            raise ValueError(
                f"Argumento numérico inválido na linha {self.line_number}."
            )

        if index < 0:
            raise ValueError(
                f"Argumento negativo na linha {self.line_number}."
            )

        if command in ("push", "pop"):
            segment = self.tokens[1]

            if segment in ("temp", "pointer"):
                limit = 7 if segment == "temp" else 1
                if index > limit:
                    raise ValueError(
                        f"Índice fora do limite para {segment}."
                    )

        return index