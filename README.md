# Calculadora de IMC

Aplicativo em Python que transforma peso e altura em um resultado fácil de entender: calcula o IMC e mostra a classificação com uma imagem.

![Tela da calculadora com altura 1.65, peso 65 e o resultado: IMC 23.88, peso ideal](tela.jpg)

## Sobre o projeto

Este é um **projeto de estudo**. Fiz por conta própria para praticar Python em um aplicativo com tela, regras e validação de dados. Segui um tutorial e completei com pesquisas no YouTube, no Google e com IA.

O mais difícil foi entender as regras do IMC e acertar o cálculo. Aprendi a transformar uma regra em código.

## O que o app faz

- Calcula o IMC com a fórmula `peso ÷ altura²`.
- Formata a altura enquanto a pessoa digita: `165` vira `1.65`.
- Aceita vírgula ou ponto no peso.
- Avisa quando falta um campo, quando o valor não é um número e quando o peso ou a altura não são maiores que zero.
- Mostra uma imagem para cada faixa, de acordo com o gênero escolhido.

## Classificação usada

| IMC | Classificação |
|---|---|
| Menor que 18,5 | Abaixo do peso |
| De 18,5 a 24,9 | Peso ideal |
| De 25 a 29,9 | Sobrepeso |
| De 30 a 34,9 | Obesidade grau 1 |
| 35 ou mais | Obesidade grau 2 ou mais |

## Como rodar

Você precisa ter o [Python](https://www.python.org/downloads/) instalado. Testei com o Python 3.12 no Windows.

```bash
git clone https://github.com/stefannymaximo/calculadora_imc.git
cd calculadora_imc
pip install -r requirements.txt
python main.py
```

## Tecnologias

- Python
- [Flet](https://flet.dev/) 0.28.3, para a interface

## Aviso

O IMC é uma referência geral para adultos e não substitui a avaliação de um profissional de saúde.

---

Feito por [Stefanny Maximo](https://stefannymaximo.github.io).
