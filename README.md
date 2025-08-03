# Validador de CPF em Python

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)

Este projeto implementa uma classe para validação de CPF (Cadastro de Pessoas Físicas) seguindo o algoritmo oficial brasileiro, com testes unitários abrangentes.

## Funcionalidades

- Valida CPF com ou sem pontuação
- Verifica se todos os dígitos são iguais (CPF inválido)
- Calcula e compara os dígitos verificadores
- Testes unitários para diferentes cenários de validação

## Requisitos

- Python 3.8+

## Instalação

Clone o repositório:

```bash
git clone https://github.com/seu-usuario/validacpf.git
cd validacpf
```

## Uso

### Como classe

```python
from src.cpf import CPF

# Validar CPF
cpf1 = CPF("529.982.247-25")
print(cpf1.validar())  # True

cpf2 = CPF("123.456.789-00")
print(cpf2.validar())  # False
```

### Como função

```python
from src.cpf import CPF

cpf = "111.444.777-35"
if CPF(cpf).validar():
    print("CPF válido")
else:
    print("CPF inválido")
```

## Testes

Para executar os testes unitários:

```bash
python -m unittest discover -s tests
```

Saída esperada:
```
......
----------------------------------------------------------------------
Ran 6 tests in 0.001s

OK
```

## Estrutura do Projeto

```
validacpf/
├── LICENSE
├── README.md
├── src/
│   ├── __init__.py
│   └── cpf.py
└── tests/
    ├── __init__.py
    └── test_cpf.py
```

## Algoritmo de Validação

1. Remove caracteres não numéricos
2. Verifica se tem exatamente 11 dígitos
3. Rejeita se todos os dígitos forem iguais
4. Calcula o primeiro dígito verificador (pesos 10 a 2)
5. Calcula o segundo dígito verificador (pesos 11 a 2)
6. Compara com os dígitos originais do CPF

## Contribuição

Contribuições são bem-vindas! Siga os passos:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/awesome-feature`)
3. Faça commit das suas alterações (`git commit -m 'Add awesome feature'`)
4. Faça push para a branch (`git push origin feature/awesome-feature`)
5. Abra um Pull Request

## Licença

Este projeto está licenciado sob a licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

---

**Exemplos de CPFs válidos para teste:**
- 529.982.247-25
- 111.444.777-35
- 123.456.789-09 (CPF didático conhecido)
- 52998224725 (sem pontuação)