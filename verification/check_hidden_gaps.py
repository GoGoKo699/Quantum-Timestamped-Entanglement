from itertools import product
from math import log
import numpy as np
for m in (2,3,4,5):
    eps=.0005
    X=np.array(list(product((0,1),repeat=m)))
    count=X.cumsum(axis=1)
    diff=count[:,None,:]-count[None,:,:]
    mask=diff[:,:,-1]==0
    a=mask*np.prod(eps/(eps+diff[:,:,:-1]**2),axis=2)
    e=np.linalg.eigvalsh(a)
    y=np.mean(e*np.log2(e))
    assert abs(y/eps**2-(m-1)/(4*log(2)))<.003
    print(m,round(y/eps**2,6))
