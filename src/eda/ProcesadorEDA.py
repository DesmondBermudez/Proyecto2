import sys

sys.path.append("/Proyecto2/")
import pandas as pd

from cargaDatos.CargadorDatos import CargadorDatos

class ProcesadorEDA(CargadorDatos):
    def __init__(self):
        super().__init__()

    """
    def res_descriptivo(self):
        pass
    
    
    def matrix(self):
        d = self.verif_consis()[0]
        num_col = None
        cont = 0
        for key, value in d.items():
            if (value == int or value == float):
                if cont == 0:
                    num_col = self.df[[key]].copy
                else:
                    num_col[key] = self.df[[key]].copy
            cont += 1
        matrix = num_col.corr()
        return matrix
        """


    def rm_col(self, *args, **kwargs):
        self.df = self.df.drop(*args, **kwargs)
        parms = self.param_set()
        return parms


    def rm_null(self, *args, **kwargs):
        self.df = self.df.dropna()
        parms = self.param_set()
        return parms


    def verif_consis(self) -> tuple:
        clear = {}
        d_i = {}
        bl = []
        for i in range(self.num_c):
            col = list(self.df.iloc[:, i])
            for j in range(self.num_f):
                tipo, valor = type(col[j]), col[j]
                t, v = type(col[j - 1]) ,col[j - 1]
                if (t == tipo) and (self.df.columns.values[i] not in bl):
                    clear.update({self.df.columns.values[i]: tipo})
                else:
                    d_i.update({"columna": self.df.columns.values[i],
                                "Tipos": [t, tipo],
                                "Pociciones" : [j-1,j]
                    }
                    )
                    if self.df.columns.values[i] not in bl:
                        bl.append(self.df.columns.values[i])
                        del clear[self.df.columns.values[i]]


        return clear, d_i


    def col_uniques(self, columnas: list) -> dict:
        d = {}
        for col in columnas:
            valores_unicos = self.df[col].unique().tolist()
            cantidad = self.df[col].nunique()
            d[col] = [cantidad, valores_unicos]
        return d


    def convert(self,columnas:list, tipo:str):
        for columna in columnas:
            match tipo:
                case "int":
                    self.df.loc[:,columna] = pd.to_numeric(self.df[columna], errors='coerce')

                case "float":
                    self.df.loc[:,columna] = self.df[columna].astype(float)

                case "str":
                    self.df.loc[:,columna] = self.df[columna].astype(str)

                case "bool":
                    self.df.loc[:,columna] = self.df[columna].astype(bool)

                case "datetime":
                    self.df.loc[:,columna] = pd.to_datetime(self.df[columna])

        return self.df