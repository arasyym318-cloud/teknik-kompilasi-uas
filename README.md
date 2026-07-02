# Tugas UAS Teknik Kompilasi

## Nama

Nama : Arasy Yamranzam Maulan

NIM : 231011402564

Kelas : 06TPLE006

---

# Representasi Tahapan Kompilasi

## Konstruksi yang Dipilih

Perulangan While

Source Code

```text
while ( x < 10 ) {
    x = x + 1
}
```

---

# Pattern (BNF)

```text
<while_stmt> ::= "while" "(" <condition> ")" "{" <statement> "}"

<condition> ::= <identifier> <operator> <value>

<statement> ::= <identifier> "=" <expression>

<expression> ::= <identifier> "+" <value>
```

---

# Tahapan Kompilasi

## 1. Analisis Leksikal

Mengubah source code menjadi token.

Contoh hasil:

```
['while', '(', 'x', '<', '10', ')', '{', 'x', '=', 'x', '+', '1', '}']
```

---

## 2. Analisis Sintaksis

Membentuk Abstract Syntax Tree (AST).

```
While
│
├── Condition
│     ├── x
│     ├── <
│     └──10
│
└── Body
      └── x = x + 1
```

---

## 3. Analisis Semantik

Program melakukan pengecekan:

- Identifier valid
- Operator valid
- Nilai numerik valid

---

## 4. Three Address Code

```
L1:
ifFalse x < 10 goto L2

t1 = x + 1

x = t1

goto L1

L2:
```

---

# Cara Menjalankan

```
python compiler.py
```
