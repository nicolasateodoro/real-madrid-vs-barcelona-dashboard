"""
Dashboard Profissional: Real Madrid vs FC Barcelona
Temporadas 2014/15 – 2017/18
Portfólio – Análise de Dados Esportivos
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

# =========================================================
# CONFIGURAÇÃO DA PÁGINA
# =========================================================
st.set_page_config(
    page_title="Real Madrid vs Barcelona | Dashboard",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# CSS PERSONALIZADO (tema escuro + cores dos times)
# =========================================================
st.markdown(
    """
    <style>
    /* Fundo geral */
    .stApp {
        background: linear-gradient(180deg, #0b0e14 0%, #12161f 100%);
        color: #f0f0f0;
    }
    /* Títulos */
    h1, h2, h3, h4 {
        color: #ffffff !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    /* Cards de métricas */
    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 16px 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    }
    div[data-testid="stMetric"] label {
        color: #a0aec0 !important;
    }
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-weight: 700;
    }
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #0d1117;
        border-right: 1px solid #1f2937;
    }
    /* Selectbox e multiselect */
    .stSelectbox label, .stMultiSelect label, .stCheckbox label {
        color: #e2e8f0 !important;
        font-weight: 600;
    }
    /* Divisor */
    hr {
        border-color: #2d3748;
    }
    /* Info boxes */
    .stAlert {
        background-color: rgba(29, 42, 68, 0.4);
        border: 1px solid #1d2a44;
    }
    /* Dataframe */
    .stDataFrame {
        border-radius: 8px;
        overflow: hidden;
    }
    /* Footer */
    .footer {
        text-align: center;
        color: #718096;
        font-size: 0.85rem;
        margin-top: 2rem;
        padding-top: 1rem;
        border-top: 1px solid #2d3748;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# =========================================================
# CORES OFICIAIS DOS TIMES
# =========================================================
CORES = {
    "Real Madrid": "#FFFFFF",      # Branco
    "Barcelona": "#A50044",        # Grená
}

CORES_BORDA = {
    "Real Madrid": "#C0C0C0",      # Prata para contraste
    "Barcelona": "#7A0033",
}

# =========================================================
# CARREGAMENTO DOS DADOS
# =========================================================
@st.cache_data
def carregar_dados():
    xlsx = "Real_Madrid_Barcelona_2014_2018_Dados_Verificaveis.xlsx"
    df_todas = pd.read_excel(xlsx, sheet_name="Todas_Competições")
    df_laliga = pd.read_excel(xlsx, sheet_name="Dados_LaLiga")
    df_resumo_temp = pd.read_excel(xlsx, sheet_name="Resumo_Temporadas")
    df_resumo_geral = pd.read_excel(xlsx, sheet_name="Resumo_Geral")
    df_elclasico = pd.read_excel(xlsx, sheet_name="Resumo_El_Clasico")
    return df_todas, df_laliga, df_resumo_temp, df_resumo_geral, df_elclasico

df, df_laliga, df_resumo_temp, df_resumo_geral, df_elclasico = carregar_dados()

# =========================================================
# LISTAS DE OPÇÕES
# =========================================================
COMPETICOES = [
    "Todas",
    "La Liga",
    "Copa del Rey",
    "UEFA Champions League",
    "Supercopa da Espanha",
]

# Estatísticas confiáveis
STATS_ABS = [
    "Gols Marcados",
    "Gols Sofridos",
    "Saldo de Gols",
    "Pontos Conquistados",
    "Jogos Disputados",
    "Vitórias",
    "Empates",
    "Derrotas",
    "Jogos sem Sofrer Gols",
    "Cartões Amarelos",
    "Cartões Vermelhos",
    "Faltas Cometidas",
]

STATS_RATE = [
    "Aproveitamento (%)",
    "Gols por Jogo",
    "Gols Sofridos por Jogo",
]

STATS_EL_CLASICO = [
    "Vitórias em El Clásicos",
    "Gols Marcados em El Clásicos",
]

TODAS_STATS = STATS_ABS + STATS_RATE + STATS_EL_CLASICO

# =========================================================
# SIDEBAR – FILTROS
# =========================================================
with st.sidebar:
    st.markdown("### ⚙️ Filtros")
    st.markdown("---")

    times = st.multiselect(
        "Times",
        options=["Real Madrid", "Barcelona"],
        default=["Real Madrid", "Barcelona"],
    )

    competicao = st.selectbox("Competição", COMPETICOES)

    estatistica = st.selectbox("Estatística principal", TODAS_STATS)

    modo_el_clasico = st.checkbox(
        "Modo El Clásico (dados dedicados)",
        help="Usa a planilha Resumo_El_Clasico com dados oficiais dos confrontos diretos.",
    )

    st.markdown("---")
    st.markdown("#### 🎨 Cores")
    st.markdown(
        f"""
        <div style="display:flex; gap:12px; align-items:center;">
            <div style="width:28px; height:28px; background:#FFFFFF; border:2px solid #C0C0C0; border-radius:6px;"></div>
            <span style="color:#fff;">Real Madrid</span>
        </div>
        <div style="display:flex; gap:12px; align-items:center; margin-top:8px;">
            <div style="width:28px; height:28px; background:#A50044; border-radius:6px;"></div>
            <span style="color:#fff;">Barcelona (Grená)</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.caption("Dados verificáveis • 2014/15 – 2017/18")
    st.caption("Fontes: FBref, UEFA, StatMuse, oGol")

# =========================================================
# TÍTULO PRINCIPAL
# =========================================================
st.title("⚽ Real Madrid vs FC Barcelona")
st.markdown("### Dashboard Comparativo • Temporadas 2014/15 – 2017/18")
st.markdown(
    "<p style='color:#a0aec0; margin-top:-10px;'>Análise profissional de desempenho em todas as competições</p>",
    unsafe_allow_html=True,
)

if not times:
    st.warning("Selecione pelo menos um time para visualizar os dados.")
    st.stop()

# =========================================================
# KPIs GERAIS (Resumo)
# =========================================================
st.markdown("## 📊 Visão Geral")

col1, col2, col3, col4 = st.columns(4)

resumo_filtrado = df_resumo_geral[df_resumo_geral["Time"].isin(times)]

with col1:
    total_titulos = int(resumo_filtrado["Títulos"].sum()) if not resumo_filtrado.empty else 0
    st.metric("Títulos Totais", total_titulos)

with col2:
    total_comp = int(resumo_filtrado["Competições_Disputadas"].sum()) if not resumo_filtrado.empty else 0
    st.metric("Competições Disputadas", total_comp)

with col3:
    gols_totais = df[df["Time"].isin(times)]["Gols Marcados"].sum()
    st.metric("Gols Marcados (todas)", int(gols_totais))

with col4:
    if len(times) == 2:
        barca_t = df_resumo_geral.loc[df_resumo_geral["Time"] == "Barcelona", "Títulos"].values[0]
        real_t = df_resumo_geral.loc[df_resumo_geral["Time"] == "Real Madrid", "Títulos"].values[0]
        st.metric("Barcelona × Real", f"{int(barca_t)} × {int(real_t)}")
    else:
        st.metric("Times selecionados", len(times))

st.divider()

# =========================================================
# LÓGICA DE FILTRAGEM
# =========================================================
df_filtrado = df[df["Time"].isin(times)].copy()

if competicao != "Todas":
    df_filtrado = df_filtrado[df_filtrado["Competição"] == competicao]

# =========================================================
# MODO EL CLÁSICO
# =========================================================
if modo_el_clasico:
    st.markdown("## 🔥 El Clásico – Confrontos Diretos")
    st.info(
        "Dados oficiais dos confrontos Real Madrid × Barcelona. "
        "Fonte: Resumo_El_Clasico."
    )

    df_ec = df_elclasico[df_elclasico["Time"].isin(times)].copy()

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("El Clásicos Disputados", int(df_ec["El Clásicos Disputados"].sum() // 2) if len(times) > 1 else int(df_ec["El Clásicos Disputados"].sum()))
    with c2:
        st.metric("Vitórias", int(df_ec["Vitórias"].sum()))
    with c3:
        st.metric("Gols Marcados", int(df_ec["Gols Marcados"].sum()))
    with c4:
        st.metric("Gols Sofridos", int(df_ec["Gols Sofridos"].sum()))

    fig_ec = go.Figure()

    for time in times:
        df_t = df_ec[df_ec["Time"] == time]
        fig_ec.add_trace(
            go.Bar(
                name=f"{time} – Vitórias",
                x=df_t["Temporada"],
                y=df_t["Vitórias"],
                marker_color=CORES[time],
                marker_line_color=CORES_BORDA[time],
                marker_line_width=1.5,
                opacity=0.95,
            )
        )

    fig_ec.update_layout(
        title="Vitórias em El Clásicos por Temporada",
        barmode="group",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(20,24,33,0.8)",
        font=dict(color="#e2e8f0"),
        xaxis=dict(title="Temporada", gridcolor="#2d3748"),
        yaxis=dict(title="Vitórias", gridcolor="#2d3748"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=420,
        margin=dict(t=80, b=40),
    )
    st.plotly_chart(fig_ec, use_container_width=True)

    fig_gols_ec = go.Figure()
    for time in times:
        df_t = df_ec[df_ec["Time"] == time]
        fig_gols_ec.add_trace(
            go.Bar(
                name=time,
                x=df_t["Temporada"],
                y=df_t["Gols Marcados"],
                marker_color=CORES[time],
                marker_line_color=CORES_BORDA[time],
                marker_line_width=1.5,
                text=df_t["Gols Marcados"],
                textposition="outside",
            )
        )

    fig_gols_ec.update_layout(
        title="Gols Marcados em El Clásicos por Temporada",
        barmode="group",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(20,24,33,0.8)",
        font=dict(color="#e2e8f0"),
        xaxis=dict(title="Temporada", gridcolor="#2d3748"),
        yaxis=dict(title="Gols", gridcolor="#2d3748"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        height=420,
        margin=dict(t=80, b=40),
    )
    st.plotly_chart(fig_gols_ec, use_container_width=True)

    with st.expander("📋 Tabela completa – El Clásico"):
        st.dataframe(df_ec, use_container_width=True, hide_index=True)

    st.stop()

# =========================================================
# VERIFICAÇÃO DE DADOS VAZIOS
# =========================================================
if df_filtrado.empty:
    st.warning("Nenhum dado encontrado para os filtros selecionados.")
    st.stop()

# =========================================================
# AGREGAÇÃO INTELIGENTE
# =========================================================
def agregar_dados(df_in, col_stat):
    if col_stat in STATS_RATE:
        agrupado = (
            df_in.groupby(["Temporada", "Time"])[col_stat]
            .mean()
            .reset_index()
        )
    else:
        agrupado = (
            df_in.groupby(["Temporada", "Time"])[col_stat]
            .sum()
            .reset_index()
        )
    return agrupado

if estatistica in df_filtrado.columns:
    df_stat = df_filtrado.dropna(subset=[estatistica])
else:
    st.error(f"Coluna '{estatistica}' não encontrada.")
    st.stop()

if df_stat.empty:
    st.warning(
        f"A estatística **{estatistica}** não possui dados suficientes "
        f"para a competição selecionada."
    )
    st.stop()

dados_agrupados = agregar_dados(df_stat, estatistica)

# =========================================================
# GRÁFICOS PRINCIPAIS
# =========================================================
st.markdown(f"## 📈 Análise: **{estatistica}**")
if competicao != "Todas":
    st.caption(f"Filtro ativo: {competicao}")

# 1. Barras
st.subheader("Comparativo por Temporada (Barras)")

fig_bar = go.Figure()

for time in times:
    df_t = dados_agrupados[dados_agrupados["Time"] == time]
    if df_t.empty:
        continue
    fig_bar.add_trace(
        go.Bar(
            name=time,
            x=df_t["Temporada"],
            y=df_t[estatistica],
            marker_color=CORES[time],
            marker_line_color=CORES_BORDA[time],
            marker_line_width=1.8,
            text=df_t[estatistica].round(1),
            textposition="outside",
            opacity=0.95,
        )
    )

fig_bar.update_layout(
    barmode="group",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(20,24,33,0.85)",
    font=dict(color="#e2e8f0", size=13),
    xaxis=dict(title="Temporada", gridcolor="#2d3748", tickfont=dict(size=12)),
    yaxis=dict(title=estatistica, gridcolor="#2d3748"),
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1,
        bgcolor="rgba(0,0,0,0)",
    ),
    height=450,
    margin=dict(t=60, b=40, l=40, r=40),
    bargap=0.25,
)
st.plotly_chart(fig_bar, use_container_width=True)

# 2. Linhas
st.subheader("Evolução Temporal (Linhas)")

fig_line = go.Figure()

for time in times:
    df_t = dados_agrupados[dados_agrupados["Time"] == time].sort_values("Temporada")
    if df_t.empty:
        continue
    fig_line.add_trace(
        go.Scatter(
            name=time,
            x=df_t["Temporada"],
            y=df_t[estatistica],
            mode="lines+markers",
            line=dict(color=CORES[time], width=3.5),
            marker=dict(
                size=11,
                color=CORES[time],
                line=dict(color=CORES_BORDA[time], width=2),
            ),
            hovertemplate=f"<b>{time}</b><br>Temporada: %{{x}}<br>{estatistica}: %{{y:.1f}}<extra></extra>",
        )
    )

fig_line.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(20,24,33,0.85)",
    font=dict(color="#e2e8f0", size=13),
    xaxis=dict(title="Temporada", gridcolor="#2d3748"),
    yaxis=dict(title=estatistica, gridcolor="#2d3748"),
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1,
        bgcolor="rgba(0,0,0,0)",
    ),
    height=420,
    margin=dict(t=60, b=40),
)
st.plotly_chart(fig_line, use_container_width=True)

# 3. Pizza
st.subheader("Proporção Total no Período")

col_pizza, col_info = st.columns([1.4, 1])

with col_pizza:
    opcoes_anos = ["Todas as temporadas"] + sorted(df_stat["Temporada"].unique().tolist())
    ano_sel = st.selectbox("Filtrar temporada para a pizza:", opcoes_anos, key="ano_pizza")

    if ano_sel == "Todas as temporadas":
        df_pizza = df_stat.copy()
    else:
        df_pizza = df_stat[df_stat["Temporada"] == ano_sel]

    if estatistica in STATS_RATE:
        dados_pizza = df_pizza.groupby("Time")[estatistica].mean().reset_index()
    else:
        dados_pizza = df_pizza.groupby("Time")[estatistica].sum().reset_index()

    fig_pizza = px.pie(
        dados_pizza,
        values=estatistica,
        names="Time",
        color="Time",
        color_discrete_map=CORES,
        hole=0.45,
    )
    fig_pizza.update_traces(
        textposition="inside",
        textinfo="percent+label",
        marker=dict(line=dict(color="#0b0e14", width=3)),
        pull=[0.03] * len(dados_pizza),
    )
    fig_pizza.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#e2e8f0", size=14),
        showlegend=True,
        legend=dict(orientation="h", y=-0.05),
        height=420,
        margin=dict(t=20, b=20, l=20, r=20),
    )
    st.plotly_chart(fig_pizza, use_container_width=True)

with col_info:
    st.markdown("#### 📌 Resumo numérico")
    for _, row in dados_pizza.iterrows():
        time = row["Time"]
        valor = row[estatistica]
        cor = CORES[time]
        st.markdown(
            f"""
            <div style="
                background: rgba(255,255,255,0.04);
                border-left: 5px solid {cor};
                padding: 14px 18px;
                border-radius: 8px;
                margin-bottom: 12px;
            ">
                <div style="font-size:0.9rem; color:#a0aec0;">{time}</div>
                <div style="font-size:1.6rem; font-weight:700; color:#fff;">
                    {valor:,.1f}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if estatistica in STATS_RATE:
        st.caption("Valores de taxa = média das competições filtradas.")
    else:
        st.caption("Valores absolutos = soma das competições filtradas.")

st.divider()

# =========================================================
# GRÁFICO EXTRA: TÍTULOS
# =========================================================
st.markdown("## 🏆 Títulos Conquistados por Temporada")

df_titulos = df_resumo_temp[df_resumo_temp["Time"].isin(times)].copy()

fig_titulos = go.Figure()
for time in times:
    df_t = df_titulos[df_titulos["Time"] == time]
    fig_titulos.add_trace(
        go.Bar(
            name=time,
            x=df_t["Temporada"],
            y=df_t["Títulos"],
            marker_color=CORES[time],
            marker_line_color=CORES_BORDA[time],
            marker_line_width=1.8,
            text=df_t["Títulos"],
            textposition="outside",
        )
    )

fig_titulos.update_layout(
    barmode="group",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(20,24,33,0.85)",
    font=dict(color="#e2e8f0"),
    xaxis=dict(title="Temporada", gridcolor="#2d3748"),
    yaxis=dict(title="Títulos", gridcolor="#2d3748", dtick=1),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    height=400,
    margin=dict(t=60, b=40),
)
st.plotly_chart(fig_titulos, use_container_width=True)

# =========================================================
# GRÁFICO EXTRA 2: LA LIGA
# =========================================================
if competicao in ["Todas", "La Liga"]:
    st.markdown("## 🏟️ Destaque La Liga – Posição e Pontos")

    df_ll = df_laliga[df_laliga["Time"].isin(times)].copy()

    fig_ll = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=("Posição Final na La Liga", "Pontos Conquistados"),
        horizontal_spacing=0.12,
    )

    for i, time in enumerate(times):
        df_t = df_ll[df_ll["Time"] == time].sort_values("Temporada")
        fig_ll.add_trace(
            go.Scatter(
                name=time,
                x=df_t["Temporada"],
                y=df_t["Posição"],
                mode="lines+markers",
                line=dict(color=CORES[time], width=3),
                marker=dict(size=10, color=CORES[time], line=dict(width=2, color=CORES_BORDA[time])),
                showlegend=True,
            ),
            row=1,
            col=1,
        )
        fig_ll.add_trace(
            go.Bar(
                name=time,
                x=df_t["Temporada"],
                y=df_t["Pontos"],
                marker_color=CORES[time],
                marker_line_color=CORES_BORDA[time],
                marker_line_width=1.5,
                showlegend=False,
            ),
            row=1,
            col=2,
        )

    fig_ll.update_yaxes(title_text="Posição", autorange="reversed", gridcolor="#2d3748", row=1, col=1)
    fig_ll.update_yaxes(title_text="Pontos", gridcolor="#2d3748", row=1, col=2)
    fig_ll.update_xaxes(gridcolor="#2d3748")
    fig_ll.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(20,24,33,0.85)",
        font=dict(color="#e2e8f0"),
        height=420,
        legend=dict(orientation="h", yanchor="bottom", y=1.08, xanchor="right", x=1),
        margin=dict(t=80, b=40),
    )
    st.plotly_chart(fig_ll, use_container_width=True)

# =========================================================
# TABELA DE DADOS
# =========================================================
with st.expander("📋 Ver dados filtrados (tabela completa)"):
    cols_mostrar = [
        "Temporada",
        "Time",
        "Competição",
        "Resultado Final",
        "Título",
        "Jogos Disputados",
        "Vitórias",
        "Empates",
        "Derrotas",
        "Pontos Conquistados",
        "Aproveitamento (%)",
        "Gols Marcados",
        "Gols Sofridos",
        "Saldo de Gols",
    ]
    cols_existentes = [c for c in cols_mostrar if c in df_filtrado.columns]
    st.dataframe(
        df_filtrado[cols_existentes].sort_values(["Temporada", "Time", "Competição"]),
        use_container_width=True,
        hide_index=True,
    )

# =========================================================
# FOOTER
# =========================================================
st.markdown(
    """
    <div class="footer">
        Dashboard desenvolvido para portfólio de tecnologia • Dados verificáveis 2014/15–2017/18<br>
        Cores: Real Madrid (branco) • FC Barcelona (grená) • Fontes: FBref, UEFA, StatMuse, oGol
    </div>
    """,
    unsafe_allow_html=True,
)