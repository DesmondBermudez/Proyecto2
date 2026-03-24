import sys

sys.path.append("/Proyecto2/")
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go




from src.eda.ProcesadorEDA import ProcesadorEDA

class Visualizacion(ProcesadorEDA):
    def __init__(self):
        super().__init__()

    def __aplicar_estilo_general(self, fig, titulo_grafico, negs=False):
        fig.update_layout(
            title=dict(text=titulo_grafico, x=0.5, font=dict(size=22)),
            template="plotly_white",
            hovermode="closest",  # Mejora la interacción con el mouse
            margin=dict(l=50, r=50, t=80, b=50),
            font=dict(family="Arial, sans-serif", size=14),
            legend=dict(
                orientation="v",  # Leyenda horizontal
                yanchor="bottom", y=1.02,
                xanchor="right", x=1
            )
        )
        if negs == True:
            fig.update_layout(
                template="plotly_white",
                bargap=0.05,  # Espacio pequeño entre barras para claridad
            )
            fig.update_xaxes(
                zeroline=True,
                zerolinewidth=3,
                zerolinecolor='Black',  # Línea gruesa en el 0
                showgrid=True
            )




        # Personalización de ejes común
        fig.update_xaxes(showline=True, linewidth=1, linecolor='black', gridcolor='LightGray')
        fig.update_yaxes(showline=True, linewidth=1, linecolor='black', gridcolor='LightGray')

        return fig


    def barplot(self, df, x, y, color, titulo_grafico, horizontal=False, barmode="group", **kwargs):
        ori = 'h' if horizontal else 'v'
        fig = px.bar(df, x=x, y=y,
                     orientation=ori,  # Específico: cambia dirección
                     color=color,
                     barmode=barmode,
                     **kwargs)
        return self.__aplicar_estilo_general(fig, titulo_grafico)


    def pieplot(self, df, valores, nombres, titulo_grafico, **kwargs):
        fig = px.pie(df, values=valores, names=nombres, **kwargs)
        fig.update_traces(
            textinfo='label+value',  # Opciones: 'label', 'value', 'none', 'label+value'
            textposition='inside'  # Fuerza el texto dentro de las rebanadas
        )
        return self.__aplicar_estilo_general(fig, titulo_grafico)

    def scatterplot(self, df, x, y, color_cat, titulo_grafico, **kwargs):
        fig = px.scatter(df, x=x, y=y, color=color_cat,
                         size_max=15,  # Específico: tamaño máximo de puntos
                         trendline="ols",
                         **kwargs)  # Específico: añade línea de regresión
        return self.__aplicar_estilo_general(fig, titulo_grafico)

    def heatmap(self, titulo_grafico:str, df= None, columna1= None, columna2= None, corr=False, **kwargs):
        dframe = self.matrix() if corr else pd.crosstab(df[columna1], df[columna2])
        fig = px.imshow(dframe,
                        text_auto=True,  # Específico: escribe los valores dentro
                        color_continuous_scale='RdBu_r',
                        **kwargs)  # Específico: escala de color térmica
        return self.__aplicar_estilo_general(fig, titulo_grafico)

    def hist(self, df, columna, nbins=30, bargap=0.05, negs=True, **kwargs):
        fig = px.histogram(df,
                           x=columna,
                           nbins=nbins,  # Específico: densidad de barras
                           marginal="box",  # Específico: añade diagrama de caja arriba
                           color_discrete_sequence=['#636EFA'],
                           **kwargs)
        fig.update_layout(bargap=bargap)
        return self.__aplicar_estilo_general(fig, f"Distribución de {columna}", negs=negs)



    def boxplot(self, df, columnas: list, titulo_grafico: str, **kwargs):
        fig = go.Figure()
        for i, col in enumerate(columnas):
            fig.add_trace(go.Box(y=df[col], name=col, **kwargs))
        return self.__aplicar_estilo_general(fig, titulo_grafico)

    def areaplot(self, df, x, y, titulo_grafico: str, **kwargs):
        fig = px.area(df, x=x, y=y, **kwargs)
        return self.__aplicar_estilo_general(fig, titulo_grafico)