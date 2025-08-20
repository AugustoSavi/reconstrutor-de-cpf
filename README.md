# Reconstrutor de CPF

Ferramenta em Python para reconstruir possíveis **CPFs válidos** a partir de um padrão parcial,  
onde os dígitos desconhecidos são representados por `?`.

---

## 📂 Estrutura do Projeto

```

CPF-Reconstructor/
│── README.md
└── main.py
```

---

## ⚙️ Funcionalidades

- Reconstrói possíveis CPFs válidos a partir de um padrão com caracteres `?`.
- Validação automática dos dígitos verificadores.
- Limita a no máximo **4 dígitos desconhecidos** para evitar explosão de combinações.
- Salva os CPFs válidos encontrados no arquivo `cpfs_validos.txt`.

---

## ▶️ Como Usar

No terminal, execute:

```bash
python main.py "123??????89"
```

* O argumento deve conter **11 caracteres**, onde:

  * Dígitos fixos → números de `0 a 9`.
  * Dígitos desconhecidos → `?`.

---

## 📄 Exemplos de Entrada

```bash
python main.py "123??????89"
```


```bash
python main.py "???456789??"
```

---

## 📤 Exemplo de Saída no Terminal

```
Indices dos '?' encontrados: [4, 5, 10]
Total de '?' encontrados: 3
Total de possibilidades a serem geradas: 1000

Gerando CPFs possíveis para o padrão: 1234??6789?

Total de CPFs válidos encontrados: 2
Processo concluído.
```

---

## 📂 Exemplo de Arquivo Gerado (`cpfs_validos.txt`)

```
12345667891
12349967892
```

---

## ⚠️ Restrições

* O padrão deve conter **somente dígitos ou `?`**.
* Máximo de **6 caracteres `?`** permitidos (evita alto custo de processamento).
* Saída gravada em `cpfs_validos.txt` no mesmo diretório do script.

---

## 📌 Requisitos

* Python **3.8+**

---

## 🔒 Aviso Legal

Este projeto é apenas para fins **educacionais e de estudo de algoritmos de validação**.
Não deve ser utilizado para gerar, manipular ou utilizar CPFs de forma ilícita.
