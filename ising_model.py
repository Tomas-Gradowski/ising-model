import numpy as np 

Sx = np.array([[0, 1],[1, 0]], dtype = complex)
Sz = np.array([[1, 0],[0, -1]], dtype = complex)
Id = np.array([[1, 0],[0, 1]], dtype = complex)
n = 10

def kron_list(lst):
    a = lst[0]  
    for i in lst[1:]:
        a = np.kron(a, i)
    return a
def sx(k):
    a = [Id]*n  
    a[k] = Sx
    return kron_list(a)
def sz(k):
    b = [Id]*n      
    b[k] = Sz
    return kron_list(b)
def ising():
    H = np.zeros((2**n, 2**n), dtype=complex)
    for k in range(n-1):
        H += sz(k) @ sz(k+1)
    for k in range(n):
        H -= sx(k)
    return H

H = ising()
E0 = np.min((np.linalg.eigh(H))[0])
print("The hamiltonian is:")
print(np.real_if_close(H))
print("its groundstate energy is:") 
print(E0)
