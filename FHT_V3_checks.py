import sys
import sympy as S
import numpy as np
import scipy
import mpmath as mp
from scipy.integrate import quad
from scipy.special import beta
print('Python:', sys.version.split()[0], 'SymPy:', S.__version__, 'NumPy:', np.__version__, 'SciPy:', scipy.__version__, 'mpmath:', mp.__version__, flush=True)
M,D,nu,k=S.symbols('M D nu k', real=True)
w=S.symbols('w',real=True)
def calc(n,q):
    c=S.symbols('c1:'+str(n+1)); X=[M]; Z=[S.Integer(1)]
    def dd(f): return S.expand((D-q*M**4-nu*M**2)*S.diff(f,M,2)+(-2*q*M**3-nu*M)*S.diff(f,M))
    for j in range(n):
        Z.append(S.integrate(-M*S.diff(X[j],M),M)+c[j]); X.append(S.expand(M*Z[-1]-dd(X[j])/4))
    sol=S.solve(S.Poly(X[-1],M).coeffs(),c,dict=True)
    if not sol:return None
    assert len(sol)==1 and set(sol[0])==set(c), sol
    sol=sol[0]; vx=sum(X[j]*k**(2*n-1-2*j) for j in range(n)); vy=-w*S.diff(vx,M)/(2*k); vz=sum(Z[j]*k**(2*n-2*j) for j in range(n+1)); v=S.Matrix([vx,vy,vz]).subs(sol).applyfunc(S.expand)
    def reduce(f):return S.rem(S.expand(f),w*w-(D-q*M**4-nu*M**2),w).expand()
    def dt(f):return S.diff(f,M)*w+S.diff(f,w)*(-2*q*M**3-nu*M)
    residual=(v.applyfunc(dt)-2*S.Matrix([M,0,k]).cross(v)).applyfunc(reduce)
    assert residual==S.zeros(3,1),residual
    norm=reduce(v.dot(v)); assert S.diff(norm,M)==0 and S.diff(norm,w)==0
    assert S.Poly(v[2],k).degree()==2*n and S.Poly(v[2],k).LC()==1
    assert norm!=0 and S.Poly(norm,k).degree()==4*n and S.Poly(norm,k).LC()==1
    return sol,v,norm
for n in range(1,7):
    sol,v,norm=calc(n,S.Rational(1,n*n));print('Level',n,'symbolic residual zero; norm independent of M and Mprime',flush=True)
    if n==4:
        print('Level 4 nu=0:',{str(c):S.expand(x.subs(nu,0)) for c,x in sol.items()},flush=True)
        assert tuple(sol[c].subs(nu,0) for c in S.symbols('c1:5'))==(0,-235*D/32,0,11025*D**2/4096)
assert calc(2,S.Rational(1,2)) is None
print('q=1/2 degree 4: no terminating solution')
# Level 1 period and phase at D=1, nu=0, from first integral.
T=beta(.25,.5); J=beta(.75,.5)
# Substitute y=1/x and rationalize to avoid cancellation at infinity.
def phase_integrand(y):
    r=np.sqrt(1+y**4/4)
    return (J/2+T*y*y/(4*(r+1)))/r
phase_correction, phase_error=quad(phase_integrand,0,1/8,epsabs=1e-12,epsrel=1e-12)
# Independent high-precision quadrature with mpmath and beta values.
with mp.workdps(60):
    tm=mp.beta(mp.mpf(1)/4,mp.mpf(1)/2)
    jm=mp.beta(mp.mpf(3)/4,mp.mpf(1)/2)
    def ref(y):
        if y==0: return jm/2
        # log1p/expm1 evaluation of 1-1/sqrt(1+y**4/4)
        z=mp.log1p(y**4/4)/2
        return -tm*mp.expm1(-z)/y**2+jm*mp.exp(-z)/2
    reference=float(mp.quad(ref,[0,mp.mpf(1)/8]))
assert abs(phase_correction-reference)<1e-11
assert phase_error<1e-10
print('T, J, phase correction at k=8, leading term:',T,J,phase_correction,J/16)
print('Phase reference (mpmath):',reference,'absolute difference:',abs(phase_correction-reference))
# SU(2) geometry, independent seeded numerical check
Q=np.diag([1.,0.])
def geometry(a,b,c,d):
    U=np.array([[a+1j*b,-c+1j*d],[c+1j*d,a-1j*b]])
    assert np.allclose(U.conj().T@U,np.eye(2),atol=1e-13,rtol=0)
    gap=np.hypot(b,np.hypot(c,d))
    if gap==0:
        # Scalar monodromy: choose Q itself, not arbitrary eigensolver vectors.
        assert np.allclose(U,a*np.eye(2),atol=0,rtol=0)
        return 0.,0.,0.
    R=np.hypot(c,d)/gap
    _,V=np.linalg.eig(U)
    delta=min(np.linalg.norm(np.outer(v,v.conj())-Q,2) for v in V.T)
    predicted=(1-np.sqrt(max(0,1-R*R)))/2
    assert R/2-1e-12<=delta<=R/np.sqrt(2)+1e-12
    return R,delta,abs(delta**2-predicted)
for case,expected in [((1,0,0,0),0),((-1,0,0,0),0),((0,1,0,0),0),((0,0,1,0),1),((0,0,0,1),1)]:
    R,delta,error=geometry(*case)
    assert abs(R-expected)<1e-12 and abs(delta-expected/np.sqrt(2))<1e-12 and error<1e-12
print('SU(2) five explicit boundary cases passed')
rng=np.random.default_rng(20261201); err=0
for _ in range(2000):
    v=rng.normal(size=4); v=v/np.linalg.norm(v)
    _,_,error=geometry(*v); err=max(err,error)
print('SU(2) 2000 samples max error:',err); assert err<1e-11
print('All programmed checks passed.')
