class Lexer:
    def tokenize(self, source: str) -> list[dict]:
        """Convert source text into a list of token dicts with line numbers.

        Comments start with ';' and blank lines are ignored.
        """
        tokens: list[dict] = []

        for line_number, raw_line in enumerate(source.splitlines(), start=1):
            line = raw_line.partition(";")[0].strip()

            if not line:
                continue

            parts = line.split()

            tokens.append({"line": line_number, "tokens": parts})

        return tokens
