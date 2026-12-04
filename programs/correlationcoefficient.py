import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats
Xs = np.array([0.0339, 0.0423, 0.213, 0.257, 0.273, 0.273, 0.450, 0.503, 0.503, \
0.637, 0.805, 0.904, 0.904, 0.910, 0.910, 1.02, 1.11, 1.11, 1.41, \
1.72, 2.03, 2.02, 2.02, 2.02])

Ys = np.array([-19.3, 30.4, 38.7, 5.52, -33.1, -77.3, 398.0, 406.0, 436.0, 320.0, 373.0, \
93.9, 210.0, 423.0, 594.0, 829.0, 718.0, 561.0, 608.0, 1.04E3, 1.10E3, \
840.0, 801.0, 519.0])
def calculate_mean(x):
    N=np.size(x)
    mean=np.sum(x)/N
    return mean
N = 24
# plt.scatter(Xs,Ys)
# plt.plot(Xs,Ys)

# meanxs=np.mean(Xs,)
# meanys=np.mean(Ys)
print('mean(Xs) = ', calculate_mean(Xs))
print('mean(Ys) = ',calculate_mean(Ys))

def calculate_standard_deviation(x):
    N=np.size(x)
    mean=calculate_mean(x)
    standard_deviation=np.sqrt((1/(N-1))*np.sum((x-mean)**2))
    return standard_deviation
print('Standard deviation(Xs) = ',calculate_standard_deviation(Xs))
print('Standard deviation(Ys) = ',calculate_standard_deviation(Ys))

def calculate_covariance(x,y):
    N=np.size(x)
    x_=calculate_mean(x)
    y_=calculate_mean(y)
    covariance=(1/(N-1))*np.sum((x-x_)*(y-y_))
    return covariance
print("Covariance(Xs,Ys) = ",calculate_covariance(Xs,Ys))

print("Correlation coefficient = ",(calculate_covariance(Xs,Ys)/(calculate_standard_deviation(Xs)*calculate_standard_deviation(Ys))))
def calculate_correlation_coefficient(x,y):
    N=np.size(x)
    x_=calculate_mean(x)
    y_=calculate_mean(y)
    Sx=calculate_standard_deviation(x)
    Sy=calculate_standard_deviation(y)
    correlation_coefficient=(1/(N-1))*(np.sum(((x-x_)/Sx)*((y-y_)/Sy)))
    return correlation_coefficient
print("Correlation coefficient = ",calculate_correlation_coefficient(Xs,Ys))
def calculate_Beta1(x,y):
    beta1=calculate_correlation_coefficient(x,y)*(calculate_standard_deviation(y)/calculate_standard_deviation(x))
    return beta1
calculate_Beta1(Xs,Ys)
def calculate_Beta0(x,y):
    beta0=calculate_mean(y)-((calculate_Beta1(x,y))*(calculate_mean(x)))
    return beta0
calculate_Beta0(Xs,Ys)

