import pandas as pd

class ProcesadorEDA:
    def __init__(self, df):
        self.__df = df

    def rm_col(self, *args, **kwargs):
        return self.__df.drop(*args, **kwargs)

    def bool_to_int(self, *args, **kwargs):
        return self.__df.astype(int)

    def res_descriptivo(self):
        pass

    def matrix(self):
        pass