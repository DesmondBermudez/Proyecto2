import sys
import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from io import StringIO

# ─── AGREGAR LA RUTA BASE DEL PROYECTO ──────────────────────────────────────────────
# El archivo está en /dashboard, subimos un nivel para llegar a /Proyecto2
#sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

# ─── IMPORTAR LAS CLASES ──────────────────────────────────────────────────────────
from src.visualizacion.Visualizacion import Visualizacion


# ─── PAGE CONFIG ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Movie Insights Dashboard",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CUSTOM CSS (idéntico al original) ─────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Root tokens ── */
:root {
    --bg:        #0d0f14;
    --surface:   #151820;
    --card:      #1c2030;
    --border:    #2a2f45;
    --accent:    #e8b84b;
    --accent2:   #4b8fe8;
    --text:      #e6e8f0;
    --muted:     #7a7f96;
    --danger:    #e85b4b;
    --success:   #4be87a;
}

/* ── Global reset ── */
html, body, [data-testid="stAppViewContainer"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}

[data-testid="stSidebar"] {
    background-color: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
}

/* ── Hide default streamlit branding ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── Section header pill ── */
.section-tag {
    display: inline-block;
    font-family: 'DM Sans', sans-serif;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--accent);
    border: 1px solid var(--accent);
    padding: 3px 10px;
    border-radius: 20px;
    margin-bottom: 6px;
}

/* ── Page title ── */
.page-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 3.6rem;
    letter-spacing: 0.04em;
    line-height: 1;
    color: var(--text);
    margin: 0 0 4px 0;
}
.page-subtitle {
    color: var(--muted);
    font-size: 0.95rem;
    font-weight: 300;
    margin-bottom: 28px;
}

/* ── KPI cards ── */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 14px;
    margin-bottom: 28px;
}
.kpi-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px 22px;
    position: relative;
    overflow: hidden;
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, var(--accent), transparent);
}
.kpi-label {
    font-size: 0.72rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 8px;
}
.kpi-value {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 2.2rem;
    color: var(--text);
    line-height: 1;
}
.kpi-sub {
    font-size: 0.75rem;
    color: var(--muted);
    margin-top: 4px;
}

/* ── Chart containers ── */
.chart-wrap {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 20px;
}
.chart-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 1.25rem;
    letter-spacing: 0.06em;
    color: var(--text);
    margin-bottom: 14px;
}

/* ── Divider ── */
.section-divider {
    border: none;
    border-top: 1px solid var(--border);
    margin: 24px 0;
}

/* ── Sidebar styles ── */
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stMultiSelect label,
[data-testid="stSidebar"] .stSlider label,
[data-testid="stSidebar"] p {
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* ── Upload area ── */
[data-testid="stFileUploader"] {
    background: var(--card) !important;
    border: 1.5px dashed var(--border) !important;
    border-radius: 10px !important;
}

/* ── Plotly fix ── */
.js-plotly-plot .plotly .bg {
    fill: transparent !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--surface); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ─── PLOTLY THEME ───────────────────────────────────────────────────────────────
PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="DM Sans, sans-serif", color="#e6e8f0", size=12),
    title=dict(font=dict(family="Bebas Neue, sans-serif", size=20, color="#e6e8f0"), x=0.5),
    legend=dict(bgcolor="rgba(0,0,0,0)", bordercolor="#2a2f45", borderwidth=1,
                font=dict(color="#e6e8f0")),
    colorway=["#e8b84b", "#4b8fe8", "#e85b4b", "#4be87a", "#b84be8", "#e84b8f", "#4be8e8"],
    margin=dict(l=50, r=30, t=60, b=50),
    xaxis=dict(showgrid=True, gridcolor="#1e2235", linecolor="#2a2f45",
               tickfont=dict(color="#7a7f96"), zerolinecolor="#2a2f45"),
    yaxis=dict(showgrid=True, gridcolor="#1e2235", linecolor="#2a2f45",
               tickfont=dict(color="#7a7f96"), zerolinecolor="#2a2f45"),
)
COLOR_SCALE = "YlOrRd"

def apply_theme(fig):
    fig.update_layout(**PLOTLY_LAYOUT)
    fig.update_xaxes(showgrid=True, gridcolor="#1e2235", linecolor="#2a2f45",
                     tickfont=dict(color="#7a7f96"), zerolinecolor="#2a2f45")
    fig.update_yaxes(showgrid=True, gridcolor="#1e2235", linecolor="#2a2f45",
                     tickfont=dict(color="#7a7f96"), zerolinecolor="#2a2f45")
    return fig

def chart_container(title: str, fig, key=None):
    st.markdown(f'<div class="chart-wrap"><div class="chart-title">{title}</div>', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True, key=key)
    st.markdown('</div>', unsafe_allow_html=True)

# ─── FUNCIÓN PARA CARGAR Y LIMPIAR DATOS USANDO LAS CLASES ──────────────────────
@st.cache_data
def load_and_process(uploaded_file):
    vis = Visualizacion()

    # Cargar CSV
    vis.csv_to_df(uploaded_file, index_col=0)

    # Eliminar columnas innecesarias
    default_drops = ["backdrop_path", "poster_path", "video", "id", "adult"]
    cols_to_drop = [c for c in default_drops if c in vis.df.columns]
    if cols_to_drop:
        vis.rm_col(cols_to_drop, axis=1)

    # Eliminar nulos
    vis.rm_null()

    # Convertir columnas numéricas
    numeric_cols = [c for c in ["vote_average", "vote_count", "popularity"] if c in vis.df.columns]
    if numeric_cols:
        vis.convert(numeric_cols, "float")

    # Agregar columnas de fecha
    if "release_date" in vis.df.columns:
        vis.add_date_columns("release_date")

    # Eliminar nulos que pudieron aparecer
    vis.rm_null()

    return vis.df, vis

# ─── SIDEBAR ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:16px 0 24px">
        <div style="font-family:'Bebas Neue',sans-serif;font-size:1.7rem;
                    color:#e8b84b;letter-spacing:0.08em;">🎬 MOVIE INSIGHTS</div>
        <div style="color:#7a7f96;font-size:0.8rem;margin-top:2px;">EDA Dashboard v1.0</div>
    </div>
    """, unsafe_allow_html=True)

    uploaded = st.file_uploader("Cargar CSV de películas", type=["csv"],
                                help="Dataset TMDB en formato CSV")
    st.markdown("---")

    st.markdown("**Filtros globales**")
    year_filter = None
    lang_filter = None
    df_full = None
    vis_instance = None

    if uploaded:
        df_full, vis_instance = load_and_process(uploaded)

        if "release_date_year" in df_full.columns:
            years = sorted(df_full["release_date_year"].dropna().unique())
            year_filter = st.select_slider("Año de estreno",
                                           options=years,
                                           value=(min(years), max(years)))
        if "original_language" in df_full.columns:
            langs = ["Todos"] + sorted(df_full["original_language"].unique().tolist())
            lang_filter = st.selectbox("Idioma original", langs)

    st.markdown("---")
    st.markdown("**Opciones de gráficas**")
    hist_bins = st.slider("Bins — Histograma", 10, 200, 60)
    top_n = st.slider("Top N películas", 5, 30, 15)
    scatter_x = st.selectbox("Scatter — Eje X", ["vote_count", "vote_average", "popularity"], index=0)
    scatter_y = st.selectbox("Scatter — Eje Y", ["popularity", "vote_average", "vote_count"], index=0)

# ─── MAIN LAYOUT ────────────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-bottom:8px">
    <span class="section-tag">Exploración de Datos</span>
</div>
<div class="page-title">MOVIE INSIGHTS</div>
<div class="page-subtitle">Análisis exploratorio del catálogo TMDB · 2020–2025</div>
""", unsafe_allow_html=True)

# ── Empty state ──────────────────────────────────────────────────────────────────
if df_full is None:
    st.markdown("""
    <div style="background:#1c2030;border:1.5px dashed #2a2f45;border-radius:14px;
                padding:60px 40px;text-align:center;margin-top:20px;">
        <div style="font-size:3rem;margin-bottom:16px;">📂</div>
        <div style="font-family:'Bebas Neue',sans-serif;font-size:1.8rem;
                    color:#e6e8f0;letter-spacing:0.06em;">CARGA TU CSV</div>
        <div style="color:#7a7f96;margin-top:8px;font-size:0.9rem;max-width:420px;margin-inline:auto;">
            Sube un archivo CSV con datos TMDB desde el panel lateral para activar
            todas las visualizaciones del dashboard.
        </div>
        <div style="margin-top:24px;color:#e8b84b;font-size:0.8rem;letter-spacing:0.08em;">
            COLUMNAS ESPERADAS: title · popularity · vote_average · vote_count ·
            release_date · original_language
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ── Apply filters ────────────────────────────────────────────────────────────────
df = df_full.copy()
if year_filter and "release_date_year" in df.columns:
    df = df[(df["release_date_year"] >= year_filter[0]) & (df["release_date_year"] <= year_filter[1])]
if lang_filter and lang_filter != "Todos" and "original_language" in df.columns:
    df = df[df["original_language"] == lang_filter]

# ── KPI row (usando métodos de la instancia para estadísticas) ────────────────────
avg_pop = round(df["popularity"].mean(), 1) if "popularity" in df.columns else "—"
avg_vote = round(df["vote_average"].mean(), 2) if "vote_average" in df.columns else "—"

st.markdown(f"""
<div class="kpi-grid">
  <div class="kpi-card">
    <div class="kpi-label">Total Películas</div>
    <div class="kpi-value">{df.shape[0]:,}</div>
    <div class="kpi-sub">{df.shape[1]} columnas</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-label">Popularidad Media</div>
    <div class="kpi-value">{avg_pop}</div>
    <div class="kpi-sub">Promedio del dataset filtrado</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-label">Calificación Media</div>
    <div class="kpi-value">{avg_vote}</div>
    <div class="kpi-sub">vote_average promedio</div>
  </div>
  <div class="kpi-card">
    <div class="kpi-label">Valores Nulos</div>
    <div class="kpi-value">{vis_instance.percent_null}%</div>
    <div class="kpi-sub">{vis_instance.ceros:,} ceros en total</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── TABS (igual que antes, usando los métodos de Visualizacion) ─────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊  Distribuciones",
    "🔥  Correlaciones",
    "🏆  Rankings",
    "🌐  Idiomas",
    "📅  Temporal",
])

# ══════════════════════════════════════════════════════════════════════════════════
# TAB 1 — DISTRIBUCIONES
# ══════════════════════════════════════════════════════════════════════════════════
with tab1:
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    sel_col = st.selectbox("Columna a visualizar", num_cols, key="hist_col")

    c1, c2 = st.columns(2)
    with c1:
        fig_hist = vis_instance.hist(df, sel_col, nbins=hist_bins, negs=True)
        fig_hist = apply_theme(fig_hist)
        chart_container(f"Distribución — {sel_col}", fig_hist, key="hist_main")
    with c2:
        top_num = num_cols[:4]
        fig_box = vis_instance.boxplot(df, top_num, "Boxplot — Variables numéricas")
        fig_box = apply_theme(fig_box)
        chart_container("Boxplot Comparativo", fig_box, key="box_comp")

    outliers_info = vis_instance.detect_outliers([sel_col])[0]
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Outliers detectados", outliers_info["cantidad"])
    col_b.metric("Límite inferior (IQR)", f"{outliers_info['limite_inf']:,.2f}")
    col_c.metric("Límite superior (IQR)", f"{outliers_info['limite_sup']:,.2f}")

    if outliers_info["cantidad"] > 0:
        out_df = df[df[sel_col].isin(outliers_info["datos"])]
        fig_out = px.strip(out_df, x=sel_col, color_discrete_sequence=["#e85b4b"])
        fig_out = apply_theme(fig_out)
        fig_out.update_layout(title=f"Distribución de outliers — {sel_col}")
        chart_container("Outliers", fig_out, key="outlier_strip")

# ══════════════════════════════════════════════════════════════════════════════════
# TAB 2 — CORRELACIONES
# ══════════════════════════════════════════════════════════════════════════════════
with tab2:
    c1, c2 = st.columns([1.1, 1])
    with c1:
        num_df = df.select_dtypes(include=[np.number])
        corr = num_df.corr()
        fig_corr = px.imshow(corr, text_auto=".2f", color_continuous_scale="RdBu_r", aspect="auto")
        fig_corr = apply_theme(fig_corr)
        fig_corr.update_layout(title="Matriz de Correlación")
        chart_container("Matriz de Correlación", fig_corr, key="corr_heat")
    with c2:
        fig_scatter = vis_instance.scatterplot(df, scatter_x, scatter_y, "vote_average", f"{scatter_x} vs {scatter_y}")
        fig_scatter = apply_theme(fig_scatter)
        chart_container(f"Scatter — {scatter_x} vs {scatter_y}", fig_scatter, key="scatter_main")

    if "original_language" in df.columns:
        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
        num_cols2 = df.select_dtypes(include=[np.number]).columns.tolist()
        cross_cat = st.selectbox("Heatmap cruzado — columna categórica", cat_cols, key="cross_cat")
        cross_num = st.selectbox("Heatmap cruzado — columna numérica (agrupada)", num_cols2, key="cross_num")

        bins = pd.cut(df[cross_num], bins=6)
        tmp = df.copy()
        tmp[f"{cross_num}_rango"] = bins.astype(str)
        fig_ct = vis_instance.heatmap("Heatmap Cruzado", df=tmp, columna1=cross_cat, columna2=f"{cross_num}_rango", corr=False)
        fig_ct = apply_theme(fig_ct)
        chart_container("Heatmap Cruzado", fig_ct, key="cross_heat")

# ══════════════════════════════════════════════════════════════════════════════════
# TAB 3 — RANKINGS
# ══════════════════════════════════════════════════════════════════════════════════
with tab3:
    metric_opts = [c for c in ["popularity", "vote_count", "vote_average"] if c in df.columns]
    sel_metric = st.selectbox("Métrica para el ranking", metric_opts, key="rank_metric")

    c1, c2 = st.columns(2)
    with c1:
        top = df.nlargest(top_n, sel_metric)[["title", sel_metric]].sort_values(sel_metric)
        fig_top = vis_instance.barplot(top, sel_metric, "title", sel_metric, f"Top {top_n} — {sel_metric}", horizontal=True)
        fig_top = apply_theme(fig_top)
        chart_container(f"Top {top_n} — {sel_metric}", fig_top, key="top_bar")
    with c2:
        if "original_language" in df.columns:
            lang_agg = (df.groupby("original_language")[sel_metric]
                        .sum()
                        .nlargest(10)
                        .reset_index())
            fig_pie = vis_instance.pieplot(lang_agg, sel_metric, "original_language", f"Proporción de {sel_metric} por idioma")
            fig_pie = apply_theme(fig_pie)
            chart_container(f"Top idiomas por {sel_metric}", fig_pie, key="pie_lang")

    if "release_date_year" in df.columns:
        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        yr_agg = (df.groupby("release_date_year")["vote_count"]
                  .sum()
                  .reset_index())
        fig_pie_year = vis_instance.pieplot(yr_agg, "vote_count", "release_date_year", "Distribución de votos por año")
        fig_pie_year = apply_theme(fig_pie_year)
        chart_container("Votos totales por año", fig_pie_year, key="pie_year")

# ══════════════════════════════════════════════════════════════════════════════════
# TAB 4 — IDIOMAS
# ══════════════════════════════════════════════════════════════════════════════════
with tab4:
    if "original_language" in df.columns:
        metric_lang = st.selectbox("Métrica", metric_opts, key="lang_metric")

        c1, c2 = st.columns(2)
        with c1:
            lang_pop = (df.groupby("original_language")[metric_lang]
                        .mean()
                        .reset_index()
                        .sort_values(metric_lang, ascending=False)
                        .head(20))
            fig_bar_avg = vis_instance.barplot(lang_pop, "original_language", metric_lang, metric_lang,
                                               f"Promedio de {metric_lang} por idioma")
            fig_bar_avg = apply_theme(fig_bar_avg)
            chart_container(f"Promedio de {metric_lang} por idioma", fig_bar_avg, key="bar_lang_avg")
        with c2:
            lang_cnt = (df["original_language"]
                        .value_counts()
                        .head(15)
                        .reset_index())
            lang_cnt.columns = ["original_language", "count"]
            fig_bar_cnt = vis_instance.barplot(lang_cnt, "original_language", "count", "count",
                                               "Cantidad de películas por idioma", horizontal=True)
            fig_bar_cnt = apply_theme(fig_bar_cnt)
            chart_container("Cantidad de películas por idioma", fig_bar_cnt, key="bar_lang_cnt")

        if "release_date_year" in df.columns:
            st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
            top_langs = df["original_language"].value_counts().head(8).index.tolist()
            df_top = df[df["original_language"].isin(top_langs)]
            yr_lang = (df_top.groupby(["release_date_year", "original_language"])
                       .size()
                       .reset_index(name="count"))
            fig_stack = px.bar(yr_lang, x="release_date_year", y="count",
                               color="original_language", barmode="stack",
                               color_discrete_sequence=px.colors.qualitative.Bold)
            fig_stack = apply_theme(fig_stack)
            fig_stack.update_layout(title="Estrenos por año e idioma")
            chart_container("Evolución por idioma", fig_stack, key="bar_stack")
    else:
        st.info("No se encontró la columna 'original_language' en el dataset.")

# ══════════════════════════════════════════════════════════════════════════════════
# TAB 5 — TEMPORAL
# ══════════════════════════════════════════════════════════════════════════════════
with tab5:
    if "release_date" in df.columns:
        freq_sel = st.radio("Frecuencia", ["M", "Q", "Y"],
                            horizontal=True,
                            format_func=lambda x: {"M": "Mensual", "Q": "Trimestral",
                                                   "Y": "Anual"}[x])
        ts = df.set_index("release_date").resample(freq_sel).size().reset_index()
        ts.columns = ["fecha", "count"]
        fig_time = vis_instance.areaplot(ts, "fecha", "count", "Estrenos en el tiempo")
        fig_time = apply_theme(fig_time)
        chart_container("Estrenos en el tiempo", fig_time, key="timeline_area")

        if "release_date_month" in df.columns:
            c1, c2 = st.columns(2)
            month_agg = df.groupby("release_date_month").size().reset_index(name="count")
            month_names = {1:"Ene",2:"Feb",3:"Mar",4:"Abr",5:"May",6:"Jun",
                           7:"Jul",8:"Ago",9:"Sep",10:"Oct",11:"Nov",12:"Dic"}
            month_agg["mes"] = month_agg["release_date_month"].map(month_names)

            with c1:
                fig_month = px.bar(month_agg, x="mes", y="count",
                                   color="count", color_continuous_scale="YlOrRd")
                fig_month = apply_theme(fig_month)
                fig_month.update_layout(title="Estrenos por mes del año")
                chart_container("Por mes", fig_month, key="bar_month")

            with c2:
                if "release_date_year" in df.columns and "popularity" in df.columns:
                    yr_pop = (df.groupby("release_date_year")["popularity"]
                              .mean()
                              .reset_index())
                    fig_yr = px.line(yr_pop, x="release_date_year", y="popularity",
                                     markers=True,
                                     color_discrete_sequence=["#e8b84b"])
                    fig_yr.update_traces(line_width=2.5,
                                         marker=dict(size=7, color="#e8b84b"))
                    fig_yr = apply_theme(fig_yr)
                    fig_yr.update_layout(title="Popularidad media por año")
                    chart_container("Popularidad anual", fig_yr, key="line_yr")
    else:
        st.info("No se encontró la columna 'release_date' en el dataset.")

# ─── FOOTER ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;padding:40px 0 20px;color:#2a2f45;font-size:0.75rem;
            letter-spacing:0.08em;text-transform:uppercase;">
    Movie Insights Dashboard · Construido con Streamlit + Plotly
</div>
""", unsafe_allow_html=True)