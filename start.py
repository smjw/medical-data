import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

data = pd.read_csv('medical_data.csv', header=0, sep=',')

print(data.describe())
print(data.info())

