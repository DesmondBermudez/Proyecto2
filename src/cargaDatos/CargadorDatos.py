import sys
from cProfile import label

sys.path.append("/Proyecto2/")

import pandas as pd

from eda.ProcesadorEDA import ProcesadorEDA


class CargadorDatos:
    def __init__(self):
        self.__data = None
        self.__df = None
        self.__num_f = None
        self.__num_c = None
        self.ProcEDA = ProcesadorEDA

    @property
    def num_f(self):
        return self.__num_f

    @property
    def num_c(self):
        return self.__num_c

    @property
    def df(self):
        return self.__df

    def csv_to_df(self, *args, **kwargs) -> pd.DataFrame:
        data = pd.read_csv(*args, **kwargs)
        self.__df = pd.DataFrame(data)
        return self.__df

    def porc_nulos(self):
        pass
