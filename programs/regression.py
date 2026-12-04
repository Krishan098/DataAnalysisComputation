import numpy as np
import os 
import sys
import matplotlib.pyplot as plt
import scipy.stats as stats
import seaborn as sns
import statsmodels.api as sm
Xs = np.array([ 0.387, 0.723, 1.00, 1.52, 5.20, 9.54, 19.2, 30.1, 39.5 ])

Ys = np.array([ 0.241, 0.615, 1.00, 1.88, 11.9, 29.5, 84.0, 165.0, 248 ])

N = 9
plt.plot(Xs,Ys)
def calculate_mean(x):
    N=np.size(x)
    mean=np.sum(x)/N
    return mean

def calculate_standard_deviation(x):
    N=np.size(x)
    mean=calculate_mean(x)
    standard_deviation=np.sqrt((1/(N-1))*np.sum((x-mean)**2))
    return standard_deviation


def calculate_correlation_coefficient(x,y):
    N=np.size(x)
    x_=calculate_mean(x)
    y_=calculate_mean(y)
    Sx=calculate_standard_deviation(x)
    Sy=calculate_standard_deviation(y)
    correlation_coefficient=(1/(N-1))*(np.sum(((x-x_)/Sx)*((y-y_)/Sy)))
    return correlation_coefficient
calculate_correlation_coefficient(Xs,Ys)

sm.qqplot(Xs,line='s')
plt.title("X distribution")
plt.show()

sm.qqplot(Ys,line='s')
plt.title("Y distribution")
plt.show()

x_=np.log(Xs)
y_=np.log(Ys)
def calculate_Beta1(x,y):
    beta1=calculate_correlation_coefficient(x,y)*(calculate_standard_deviation(y)/calculate_standard_deviation(x))
    return beta1
calculate_Beta1(x_,y_)