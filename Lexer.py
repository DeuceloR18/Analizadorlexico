import re
import sys


class Lexer:
    RESERVED_WORDS = {
        "if", "else", "while", "for", "return", "break",
        "int", "float", "char", "bool", "string", "void",
        "true", "false"
    }

    TOKEN_RULES = [
        ("COMMENT",     r'//.*|#.*'),
        ("BLOCK_COMMENT", r'/\*[\s\S]*?\*/'),
        ("NUMBER",      r'\d+(\.\d+)?'),
        ("STRING",      r'"[^"\n]*"|\'[^\'\n]*\''),
        ("IDENTIFIER",  r'[A-Za-z_]\w*'),
        ("OPERATOR",    r'==|!=|<=|>=|\+|\-|\*|/|='),
        ("SYMBOL",      r'[(){};,]'),
        ("WHITESPACE",  r'\s+'),
        ("ERROR",       r'.'),
    ]

    def __init__(self):
        self.master_regex = self._compile_regex()

    def _compile_regex(self):
        return "|".join(
            f"(?P<{name}>{pattern})"
            for name, pattern in self.TOKEN_RULES
        )

    def tokenize(self, source_code):
        tokens = []

        for match in re.finditer(self.master_regex, source_code):
            token_type = match.lastgroup
            lexeme = match.group()

            if token_type in ("WHITESPACE", "COMMENT", "BLOCK_COMMENT"):
                continue

            if token_type == "IDENTIFIER" and lexeme in self.RESERVED_WORDS:
                token_type = "KEYWORD"

            if token_type == "ERROR":
                raise ValueError(f"Símbolo inválido: {lexeme}")

            line_number = source_code.count("\n", 0, match.start()) + 1

            tokens.append({
                "type": token_type,
                "value": lexeme,
                "line": line_number
            })

        return tokens


def main():
    if len(sys.argv) < 2:
        print("Uso: python lexer.py archivo.txt")
        sys.exit(1)

    file_name = sys.argv[1]

    with open(file_name, "r", encoding="utf8") as file:
        content = file.read()

    lexer = Lexer()
    token_list = lexer.tokenize(content)

    print(f"{'LEXEMA':<20}{'TOKEN':<15}{'LINEA'}")
    print("-" * 45)

    for token in token_list:
        print(f"{token['value']:<20}{token['type']:<15}{token['line']}")


if __name__ == "__main__":
    main()
