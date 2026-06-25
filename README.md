# Simulador da 2ª Lei de Newton (F = m·a)

## Visão geral
Este projeto implementa um simulador interativo em Python para demonstrar a 2ª Lei de Newton. O usuário pode variar:
- Força resultante (F) em Newtons (N)
- Massa (m) em quilogramas (kg)

O sistema calcula e exibe a aceleração (a) em m/s² usando:
F = m·a  ⇒  a = F/m

Além do valor numérico, o aplicativo gera gráficos para evidenciar as relações:
- a vs F (massa fixa): relação linear
- a vs m (força fixa): relação inversa

## Objetivo do simulador
- Visualizar como a aceleração depende da força e da massa no modelo ideal.
- Confirmar a validade da 2ª Lei de Newton por meio de simulação computacional.

## Tecnologias
- Python 3
- Streamlit
- NumPy
- Matplotlib

## Estrutura do projeto
simulador-newton/
  app.py
  requirements.txt
  README.md
  .gitignore

## Requisitos
- Ubuntu/Debian com Python 3
- python3-venv

## Como executar (Ubuntu)
1) Ative o ambiente virtual:
cd ~/TFisica1
source .venv/bin/activate

2) Instale as dependências:
cd ~/TFisica1/simulador-newton
pip install -r requirements.txt

3) Execute o app:
streamlit run app.py

4) Acesse no navegador:
http://localhost:8501

Para encerrar, pressione Ctrl + C.

## Como usar
- Ajuste os valores de F e m.
- Observe a aceleração calculada e os gráficos exibidos.

## Considerações físicas
O simulador utiliza um modelo ideal, considerando força resultante sem atrito ou resistência do ar.

