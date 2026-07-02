import re

class WhileCompiler:

    def __init__(self, source_code):
        self.source_code = source_code
        self.label = 1
        self.temp = 1

    # Membuat label baru
    def new_label(self):
        lbl = f"L{self.label}"
        self.label += 1
        return lbl

    # Membuat temporary variable
    def new_temp(self):
        tmp = f"t{self.temp}"
        self.temp += 1
        return tmp

    # ==========================
    # 1. ANALISIS LEKSIKAL
    # ==========================
    def lexical_analysis(self):
        pattern = r'while|[A-Za-z_]\w*|\d+|<=|>=|==|!=|<|>|\+|-|\*|/|=|\(|\)|\{|\}'
        tokens = re.findall(pattern, self.source_code)

        print("===== ANALISIS LEKSIKAL =====")
        print(tokens)

        return tokens

    # ==========================
    # 2. ANALISIS SINTAKSIS
    # ==========================
    def syntax_analysis(self, tokens):

        if tokens[0] != "while":
            raise SyntaxError("Keyword while tidak ditemukan.")

        ast = {
            "type": "While",
            "condition": {
                "left": tokens[2],
                "operator": tokens[3],
                "right": tokens[4]
            },
            "body": {
                "variable": tokens[7],
                "operator": tokens[10],
                "value": tokens[11]
            }
        }

        print("\n===== ABSTRACT SYNTAX TREE =====")
        print(ast)

        return ast

    # ==========================
    # 3. ANALISIS SEMANTIK
    # ==========================
    def semantic_analysis(self, ast):

        print("\n===== ANALISIS SEMANTIK =====")

        if not ast["condition"]["left"].isidentifier():
            raise Exception("Identifier tidak valid")

        if ast["condition"]["operator"] not in ["<", ">", "<=", ">=", "==", "!="]:
            raise Exception("Operator tidak valid")

        if not ast["condition"]["right"].isdigit():
            raise Exception("Nilai harus berupa angka")

        print("Semantik VALID")

    # ==========================
    # 4. GENERASI TAC
    # ==========================
    def generate_TAC(self, ast):

        print("\n===== THREE ADDRESS CODE =====")

        L1 = self.new_label()
        L2 = self.new_label()
        T1 = self.new_temp()

        print(f"{L1}:")
        print(f"ifFalse {ast['condition']['left']} {ast['condition']['operator']} {ast['condition']['right']} goto {L2}")
        print(f"{T1} = {ast['body']['variable']} + {ast['body']['value']}")
        print(f"{ast['body']['variable']} = {T1}")
        print(f"goto {L1}")
        print(f"{L2}:")


# ==========================
# MAIN PROGRAM
# ==========================

source = "while ( x < 10 ) { x = x + 1 }"

print("SOURCE CODE")
print(source)

compiler = WhileCompiler(source)

tokens = compiler.lexical_analysis()

ast = compiler.syntax_analysis(tokens)

compiler.semantic_analysis(ast)

compiler.generate_TAC(ast)
