# 🍜 SaborExpress

Sistema de gerenciamento de restaurantes via terminal — cadastre, liste e alterne o status de restaurantes de forma simples e rápida.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)
![Licença](https://img.shields.io/badge/licença-MIT-green)

---

## ✨ Funcionalidades

- **Cadastrar restaurante** — adiciona um novo restaurante com nome e categoria
- **Listar restaurantes** — exibe todos os restaurantes cadastrados
- **Ativar / Desativar restaurante** — alterna o estado ativo/inativo de um restaurante existente
- **Interface colorida** — arte ASCII com o nome do programa no terminal

---

## 🧠 Conceitos aplicados

| Conceito         | Onde está presente no código        |
|------------------|-------------------------------------|
| Listas e dicionários | Lista `restaurantes` com dicts  |
| Funções          | `main()`, `menu()`, `cadastra_novo_restaurante()`, etc. |
| Condicionais     | `if/elif/else` no `escolherOpicao()` |
| Tratamento de erros | `try/except` na escolha da opção |
| Loops e iteração | `for` em `listarRestaurante()` e `alternar_estado_restaurante()` |
| Manipulação de terminal | `os.system('cls')` para limpar a tela |

---

## 🚀 Como executar

### Pré-requisitos

- Python **3.6** ou superior instalado

### Passos

> 💡 **Dica para macOS/Linux:** O código usa `os.system('cls')` (comando do Windows). Para rodar no Mac ou Linux, troque `'cls'` por `'clear'` dentro das funções `main()` e `finalizar_app()`.

---

## 📖 Uso

Ao executar, você verá o banner do **SaborExpress** seguido do menu:
