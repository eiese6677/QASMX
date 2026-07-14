class Lexer:


    def tokenize(self, source):

        tokens=[]


        for line_number,line in enumerate(
            source.splitlines(),
            start=1
        ):


            line=line.strip()


            # 빈 줄
            if not line:
                continue


            # 주석 제거
            if ";" in line:

                line=line.split(";")[0]


            line=line.strip()


            if not line:
                continue



            parts=line.split()


            tokens.append(
                {
                    "line":line_number,
                    "tokens":parts
                }
            )


        return tokens