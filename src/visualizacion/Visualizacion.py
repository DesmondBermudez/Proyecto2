import sys

sys.path.append("/Proyecto2/")
import pandas as pd
import plotly.express as px



from eda.ProcesadorEDA import ProcesadorEDA

class Visualizacion(ProcesadorEDA):
    def __init__(self):
        super().__init__()

    def __aplicar_estilo_general(self, fig, titulo_grafico):
        """Aplica una estética uniforme a cualquier figura de Plotly."""
        fig.update_layout(
            title=dict(text=titulo_grafico, x=0.5, font=dict(size=22)),
            template="plotly_white",  # Fondo limpio
            hovermode="closest",  # Mejora la interacción con el mouse
            margin=dict(l=50, r=50, t=80, b=50),
            font=dict(family="Arial, sans-serif", size=14),
            legend=dict(
                orientation="h",  # Leyenda horizontal
                yanchor="bottom", y=1.02,
                xanchor="right", x=1
            )
        )
        # Personalización de ejes común
        fig.update_xaxes(showline=True, linewidth=1, linecolor='black', gridcolor='LightGray')
        fig.update_yaxes(showline=True, linewidth=1, linecolor='black', gridcolor='LightGray')

        return fig


    def barplot(self, x, y, color, horizontal=False, barmode="group", **kwargs):
        ori = 'h' if horizontal else 'v'
        fig = px.bar(self.df, x=x, y=y,
                     orientation=ori,  # Específico: cambia dirección
                     text_auto='.2s',  # Específico: muestra valores sobre las barras
                     color=color,
                     barmode=barmode,
                     **kwargs)
        return self.__aplicar_estilo_general(fig, "Comparativa de Categorías")


    def pieplot(self, valores, nombres, **kwargs):
        fig = px.pie(self.df, values=valores, names=nombres, **kwargs)
        return self.__aplicar_estilo_general(fig, "Distribución Porcentual")

    def scatterplot(self, x, y, color_cat, **kwargs):
        fig = px.scatter(self.df, x=x, y=y, color=color_cat,
                         size_max=15,  # Específico: tamaño máximo de puntos
                         trendline="ols",
                         **kwargs)  # Específico: añade línea de regresión
        return self.__aplicar_estilo_general(fig, "Relación entre Variables")

    def heatmap(self, **kwargs):
        fig = px.imshow(self.matrix(),
                        text_auto=True,  # Específico: escribe los valores dentro
                        color_continuous_scale='RdBu_r',
                        **kwargs)  # Específico: escala de color térmica
        return self.aplicar_estilo_general(fig, "Matriz de Correlación")

    def hist(self, columna, **kwargs):
        fig = px.histogram(self.df, x=columna,
                           nbins=30,  # Específico: densidad de barras
                           marginal="box",  # Específico: añade diagrama de caja arriba
                           color_discrete_sequence=['#636EFA'],
                           **kwargs)
        return self.__aplicar_estilo_general(fig, f"Distribución de {columna}")