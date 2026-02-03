# Lexical Analyzer for Regular Expressions
# Single-file Python program

class Token:
    def __init__(self, token_type, value):
        self.token_type = token_type
        self.value = value

    def __str__(self):
        return f"<{self.token_type}, {self.value}>"

    def __repr__(self):
        return self.__str__()


class RegexLexer:
    def __init__(self, regex):
        self.regex = regex
        self.pos = 0
        self.length = len(regex)

    def next_token(self):
        if self.pos >= self.length:
            return None

        ch = self.regex[self.pos]

        # Operators
        if ch == '|':
            self.pos += 1
            return Token("UNION", "|")

        elif ch == '*':
            self.pos += 1
            return Token("STAR", "*")

        elif ch == '+':
            self.pos += 1
            return Token("PLUS", "+")

        elif ch == '?':
            self.pos += 1
            return Token("QUESTION", "?")

        elif ch == '(':
            self.pos += 1
            return Token("LPAREN", "(")

        elif ch == ')':
            self.pos += 1
            return Token("RPAREN", ")")

        elif ch == '.':
            self.pos += 1
            return Token("DOT", ".")

        # Character class [a-z]
        elif ch == '[':
            start = self.pos
            self.pos += 1
            while self.pos < self.length and self.regex[self.pos] != ']':
                self.pos += 1
            self.pos += 1  # consume ']'
            return Token("CHAR_CLASS", self.regex[start:self.pos])

        # Escaped character \*
        elif ch == '\\':
            self.pos += 1
            if self.pos < self.length:
                escaped = self.regex[self.pos]
                self.pos += 1
                return Token("ESCAPED_CHAR", escaped)

        # Literal character
        else:
            self.pos += 1
            return Token("LITERAL", ch)

    def tokenize(self):
        tokens = []
        while True:
            token = self.next_token()
            if token is None:
                break
            tokens.append(token)
        return tokens


# -------- MAIN --------
if __name__ == "__main__":
    regex = input("Enter Regular Expression: ")

    lexer = RegexLexer(regex)
    tokens = lexer.tokenize()

    print("\nLexical Tokens:")
    for token in tokens:
        print(token)
