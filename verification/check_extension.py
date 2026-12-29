"""Check the tilted generator and one exact state minimum."""
import numpy as np
from scipy.linalg import expm
from math import ceil,pi,atan,sqrt

a = 1.
O = sqrt(13/8)
eta = 19/26
d = .31
T = 1.37
def gen(z):
    return np.array([[0, 2*a*(1-eta+eta*z),-O],
                     [0,-2*a,O],[O/2,-O/2,-a]])+d*(z-1)*np.eye(3)

pe = O**2/(2*O**2+4*a*a)
v = np.array([1-pe,pe,2*a*pe/O])
l = np.array([1.,1.,0.])
def pgf(z):
    return l @ expm(T*gen(z)) @ v
assert np.linalg.norm(gen(1)@v)<1e-12 and abs(pgf(1)-1)<1e-12
for z in [0.,.5,1.,3.,32.,2.+3.j]:
    u = np.linalg.eigvals(gen(z)) - d*(z-1) + a
    assert max(abs(u**3+(O**2-a*a)*u-(1-eta+eta*z)*a*O**2))<2e-10
step = 1e-5
mean = (pgf(1+step)-pgf(1-step))/(2*step)
assert abs(mean-T*(d+2*a*eta*pe))<1e-8
roots = np.linalg.eigvals(gen(0))
g = max(roots.real)-min(roots.real)
b = max(roots.imag)
assert ceil(pi/atan(g/b)) == 5
print("void, mean, timestamp states", pgf(0),mean,ceil(pi/atan(g/b)))
