import re

class WhileCompiler:

    def __init__(self, source):
        self.source = source
        self.label = 1
        self.temp = 1

    def new_label(self):
        label = f"L{self.label}"
        self.label += 1
        return label

    def new_temp(self):
        temp = f"t{self.temp}"
        self.temp += 1
        return temp

    # Analisis Leksikal
    def lexical_analysis(self):
        pattern = r'while|[A-Za-z_]\w*|\d+|<=|>=|==|!=|<|>|\+|-|\*|/|=|\(|\)|\{|\}'
        tokens = re.findall(pattern, self.source)
        return tokens

    # Analisis Sintaksis
    def syntax_analysis(self, tokens):

        if tokens[0] != "while":
            raise SyntaxError("Harus diawali keyword while")

        ast = {
            "type": "While",
            "condition": tokens[2:5],
            "body": tokens[7:12]
        }

        return ast

    # Analisis Semantik
    def semantic_analysis(self, ast):

        cond = ast["condition"]

        if not cond[0].isidentifier():
            raise Exception("Identifier tidak valid")

        if cond[1] not in ["<", ">", "<=", ">=", "==", "!="]:
            raise Exception("Operator tidak valid")

        if not cond[2].isdigit():
            raise Exception("Nilai harus angka")

        print("Semantic Analysis : VALID")

    # Three Address Code
    def generate_TAC(self, ast):

        L1 = self.new_label()
        L2 = self.new_label()
        T1 = self.new_temp()

        cond = ast["condition"]
        body = ast["body"]

        tac = []

        tac.append(f"{L1}:")
        tac.append(f"ifFalse {cond[0]} {cond[1]} {cond[2]} goto {L2}")
        tac.append(f"{T1} = {body[2]} + {body[4]}")
        tac.append(f"{body[0]} = {T1}")
        tac.append(f"goto {L1}")
        tac.append(f"{L2}:")

        return tac


source = "while ( x < 10 ) { x = x + 1 }"

compiler = WhileCompiler(source)

print("===== SOURCE CODE =====")
print(source)

print("\n===== LEXICAL ANALYSIS =====")
tokens = compiler.lexical_analysis()
print(tokens)

print("\n===== SYNTAX ANALYSIS =====")
ast = compiler.syntax_analysis(tokens)
print(ast)

print("\n===== SEMANTIC ANALYSIS =====")
compiler.semantic_analysis(ast)

print("\n===== THREE ADDRESS CODE =====")

for line in compiler.generate_TAC(ast):
    print(line)
