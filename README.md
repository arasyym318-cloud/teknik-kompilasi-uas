# Tugas UAS Teknik Kompilasi

## Nama
Nama : Arasy

NIM : 231011402564

Kelas : 06TPLE006

---

## Konstruksi yang Dipilih

Perulangan While

---

## Pattern (BNF)

```
<while_stmt> ::= "while" "(" <condition> ")" "{" <statement> "}"

<condition> ::= <identifier> <operator> <value>

<statement> ::= <identifier> "=" <expression>

<expression> ::= <identifier> "+" <value>
```

---

## Tahapan Kompilasi

### Analisis Leksikal
Program memecah source code menjadi token.

### Analisis Sintaksis
Program membentuk AST sederhana.

### Analisis Semantik
Program memvalidasi identifier, operator, dan nilai.

### Three Address Code
Program menghasilkan kode antara (TAC).

---

## Cara Menjalankan

```
python compiler.py
```
