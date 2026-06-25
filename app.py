import streamlit as st
import numpy as np
import matplotlib.pyplot as plt


st.set_page_config(page_title="Simulador - 2ª Lei de Newton", layout="centered")

st.title("Simulador da 2ª Lei de Newton (F = m·a)")
st.write(
    "Varie a **força resultante (F)** e a **massa (m)** e observe a aceleração calculada por **a = F / m**. "
    "Os gráficos mostram as relações **a vs F** (massa fixa) e **a vs m** (força fixa)."
)

st.divider()

# ===== Escolha do método de entrada =====
modo = st.radio(
    "Modo de entrada de dados",
    options=["Sliders (exploração rápida)", "Teclado (valores exatos)"],
    horizontal=True
)

col1, col2 = st.columns(2)

if modo.startswith("Sliders"):
    with col1:
        F = st.slider(
            "Força resultante F (N)",
            min_value=-100.0,
            max_value=100.0,
            value=10.0,
            step=0.1
        )
    with col2:
        m = st.slider(
            "Massa m (kg)",
            min_value=0.1,
            max_value=50.0,
            value=1.0,
            step=0.1
        )
else:
    with col1:
        F = st.number_input(
            "Força resultante F (N)",
            min_value=-1000.0,
            max_value=1000.0,
            value=10.0,
            step=0.1,
            format="%.2f"
        )
    with col2:
        m = st.number_input(
            "Massa m (kg)",
            min_value=0.1,      # impede zero
            max_value=1000.0,
            value=1.0,
            step=0.1,
            format="%.2f"
        )

# ===== Cálculos =====
a = F / m
F_reconstruida = m * a
erro = F - F_reconstruida

# ===== Resultados =====
st.subheader("Resultado")
c1, c2, c3 = st.columns(3)
c1.metric("Força F (N)", f"{F:.2f}")
c2.metric("Massa m (kg)", f"{m:.2f}")
c3.metric("Aceleração a (m/s²)", f"{a:.3f}")

st.caption(
    "Cheque de consistência do modelo ideal: F deve ser igual a m·a "
    f"(aqui: m·a = {F_reconstruida:.2f} N; diferença = {erro:.6f} N)."
)

st.divider()
st.subheader("Gráficos")

# ===== Gráfico 1: a vs F (massa fixa) =====
F_vals = np.linspace(-100, 100, 400)
a_vals_F = F_vals / m

fig1, ax1 = plt.subplots()
ax1.plot(F_vals, a_vals_F)
ax1.axhline(0, linewidth=1)
ax1.axvline(0, linewidth=1)

# Ponto atual e linhas auxiliares
ax1.scatter([F], [a])
ax1.axvline(F, linewidth=1)
ax1.axhline(a, linewidth=1)

ax1.set_xlabel("Força F (N)")
ax1.set_ylabel("Aceleração a (m/s²)")
ax1.set_title(f"a vs F (massa fixa m = {m:.2f} kg)")
st.pyplot(fig1)

# ===== Gráfico 2: a vs m (força fixa) =====
m_vals = np.linspace(0.1, 50.0, 400)
a_vals_m = F / m_vals

fig2, ax2 = plt.subplots()
ax2.plot(m_vals, a_vals_m)
ax2.axhline(0, linewidth=1)

# Ponto atual e linhas auxiliares
ax2.scatter([m], [a])
ax2.axvline(m, linewidth=1)
ax2.axhline(a, linewidth=1)

ax2.set_xlabel("Massa m (kg)")
ax2.set_ylabel("Aceleração a (m/s²)")
ax2.set_title(f"a vs m (força fixa F = {F:.2f} N)")
st.pyplot(fig2)

st.divider()

# ===== Interpretação com resultados atuais =====
st.subheader("Interpretação física (com resultado da simulação)")

inclinacao = 1 / m  # (m/s²)/N

st.write(
    f"""
**Lei usada:** 2ª Lei de Newton  
\[
F = m \cdot a \\quad \\Rightarrow \\quad a = \\frac{{F}}{{m}}
\]

**Resultado atual (simulação):**
- Força: **F = {F:.2f} N**
- Massa: **m = {m:.2f} kg**
- Aceleração calculada: **a = {a:.3f} m/s²**

**O que isso evidencia nos gráficos:**
- **a vs F (m fixa):** é **linear** e a inclinação é **1/m = {inclinacao:.4f} (m/s²)/N**.
- **a vs m (F fixa):** é **inversa**; quando **m aumenta**, **a diminui**.
- Sinal: se **F < 0**, então **a < 0** (sentido oposto ao eixo adotado).
"""
)

# (Opcional) exemplos rápidos para relatório
st.divider()
if st.checkbox("Mostrar exemplos numéricos rápidos (para o relatório)", value=False):
    exemplos = [
        {"F (N)": 10.0, "m (kg)": 1.0},
        {"F (N)": 20.0, "m (kg)": 1.0},
        {"F (N)": 20.0, "m (kg)": 2.0},
        {"F (N)": -10.0, "m (kg)": 5.0},
    ]
    st.table(
        {
            "F (N)": [e["F (N)"] for e in exemplos],
            "m (kg)": [e["m (kg)"] for e in exemplos],
            "a (m/s²)": [round(e["F (N)"] / e["m (kg)"], 3) for e in exemplos],
        }
    )
