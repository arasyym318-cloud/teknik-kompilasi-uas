# Tugas Proyek Akhir
# Representasi Tahapan Kompilasi

## Konstruksi: Percabangan (If-Else)
### Bahasa Pemrograman: C++

---

# 1. Pilihan Konstruksi

Pada tugas ini saya memilih konstruksi **percabangan (if-else)**.

Percabangan **if-else** merupakan salah satu struktur kontrol yang digunakan untuk menentukan keputusan berdasarkan suatu kondisi. Apabila kondisi bernilai benar (*true*), maka program akan menjalankan blok **if**, sedangkan jika kondisi bernilai salah (*false*), maka program akan menjalankan blok **else**.

Program yang dibuat mensimulasikan proses kerja compiler mulai dari proses **Analisis Leksikal**, **Analisis Sintaksis**, **Analisis Semantik**, hingga menghasilkan **Three Address Code (TAC)**.

---

# 2. Pattern (Grammar / BNF)

Grammar yang digunakan pada program adalah sebagai berikut:

```text
<if_stmt> ::= "if" "(" <condition> ")" "{"
              <statement>
              "}"
              "else"
              "{"
              <statement>
              "}"

<condition> ::= <identifier> <operator> <value>

<statement> ::= <identifier> "=" <value>

<operator> ::= ">" | "<" | ">=" | "<=" | "==" | "!="
```

Grammar tersebut menjelaskan bahwa sebuah percabangan terdiri dari:

- Keyword **if**
- Kondisi
- Blok statement
- Keyword **else**
- Blok statement

---

# 3. Tahapan Kompilasi

Program terdiri dari empat tahapan utama.

```
Source Code
      │
      ▼
Analisis Leksikal
      │
      ▼
Analisis Sintaksis
      │
      ▼
Analisis Semantik
      │
      ▼
Three Address Code (TAC)
```

---

## A. Analisis Leksikal (Lexical Analysis)

Tahap ini bertugas membaca source code kemudian memecahnya menjadi token-token yang dikenali compiler.

Contoh input:

```cpp
if (x > 5)
{
    y = 1;
}
else
{
    y = 0;
}
```

Hasil token:

```
IF
(
IDENTIFIER(x)
>
NUMBER(5)
)
{
IDENTIFIER(y)
=
NUMBER(1)
;
}
ELSE
{
IDENTIFIER(y)
=
NUMBER(0)
;
}
```

Tahap ini hanya mengenali bentuk kata tanpa memeriksa apakah susunan program sudah benar.

---

## B. Analisis Sintaksis (Syntax Analysis)

Pada tahap ini parser memeriksa apakah susunan token sudah sesuai dengan grammar yang telah dibuat.

Jika sintaks benar maka parser akan membentuk **Abstract Syntax Tree (AST)**.

Contoh AST:

```
IfElse

├── Condition
│   ├── x
│   ├── >
│   └── 5

├── Then
│   └── y = 1

└── Else
    └── y = 0
```

AST digunakan untuk merepresentasikan struktur program sehingga lebih mudah diproses pada tahap berikutnya.

---

## C. Analisis Semantik (Semantic Analysis)

Tahap semantik digunakan untuk memastikan bahwa program memiliki makna yang benar.

Pada program ini dilakukan pengecekan sederhana, yaitu:

- Memastikan variabel telah dideklarasikan atau digunakan dengan benar.
- Memastikan tidak terdapat kesalahan penggunaan variabel.

Contoh:

Input:

```cpp
if (m > 1)
{
    n = 1;
}
else
{
    n = 0;
}
```

Output:

```
Semantic Error

Variabel m belum dideklarasikan.
```

Apabila tidak ditemukan kesalahan, maka proses akan dilanjutkan ke tahap berikutnya.

---

## D. Three Address Code (TAC)

Tahap terakhir adalah mengubah AST menjadi **Three Address Code (TAC)**.

Contoh input:

```cpp
if (x > 5)
{
    y = 1;
}
else
{
    y = 0;
}
```

Hasil TAC:

```
ifFalse x > 5 goto L1

y = 1

goto L2

L1:

y = 0

L2:
```

Kode TAC digunakan sebagai representasi kode antara sebelum diterjemahkan menjadi kode mesin.

---

# 4. Contoh Hasil Program

## Contoh 1

### Input

```cpp
if (x > 5)
{
    y = 1;
}
else
{
    y = 0;
}
```

### Token

```
IF
(
IDENTIFIER(x)
>
NUMBER(5)
)
{
IDENTIFIER(y)
=
NUMBER(1)
}
ELSE
{
IDENTIFIER(y)
=
NUMBER(0)
}
```

### AST

```
IfElse

Condition

x > 5

Then

y = 1

Else

y = 0
```

### TAC

```
ifFalse x > 5 goto L1

y = 1

goto L2

L1

y = 0

L2
```

---

## Contoh 2

### Input

```cpp
if (a > b)
{
    max = a;
}
else
{
    max = b;
}
```

### TAC

```
ifFalse a > b goto L1

max = a

goto L2

L1

max = b

L2
```

---

## Contoh 3

### Input

```cpp
if (nilai >= 75)
{
    hasil = 1;
}
else
{
    hasil = 0;
}
```

### TAC

```
ifFalse nilai >= 75 goto L1

hasil = 1

goto L2

L1

hasil = 0

L2
```

---

# 5. Cara Menjalankan Program

Compile program menggunakan compiler C++.

```bash
g++ ifelse_compiler.cpp -o ifelse_compiler
```

Kemudian jalankan program.

```bash
./ifelse_compiler
```

Program akan menampilkan hasil Analisis Leksikal, Analisis Sintaksis, Analisis Semantik, dan Three Address Code (TAC).

---

# 6. Kesimpulan

Berdasarkan implementasi yang telah dibuat, dapat disimpulkan bahwa proses kompilasi terdiri dari beberapa tahapan yang saling berhubungan.

Tahap **Analisis Leksikal** bertugas memecah source code menjadi token-token. Selanjutnya **Analisis Sintaksis** memeriksa kesesuaian struktur program dengan grammar yang telah ditentukan dan membentuk Abstract Syntax Tree (AST). Setelah itu **Analisis Semantik** melakukan pengecekan terhadap penggunaan variabel agar tidak terjadi kesalahan. Tahap terakhir yaitu **Three Address Code (TAC)** menghasilkan representasi kode antara yang lebih sederhana sebelum nantinya diterjemahkan menjadi kode mesin.

Melalui simulasi ini dapat dipahami bagaimana proses kerja compiler pada konstruksi **if-else**, mulai dari membaca source code hingga menghasilkan kode antara.
