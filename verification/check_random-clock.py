import numpy as np
from scipy.linalg import expm
from math import exp
for a,w,e,d in [(1.,.7,.6,0.),(.5,1.,1.,.2),(.5,1.,.9,0.)]:
 for z in (0.,1.,2.):
  A=np.array([[0,2*a*(1-e+e*z),-w],[0,-2*a,w],[w/2,-w/2,-a]])+d*(z-1)*np.eye(3)
  for t,mu in ((.2,.8),(.4,2.)):
   E=expm(t*A)
   total=np.zeros_like(E)
   term=exp(-mu)*np.eye(3)
   for k in range(60):
    total+=term
    term=mu/(k+1)*term@E
   assert np.max(abs(total-expm(mu*(E-np.eye(3)))))<1e-11
print('Poisson sum and nested exponential agree in 18 cases.')
