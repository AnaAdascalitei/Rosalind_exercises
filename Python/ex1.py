'''
a = 947
b = 933

result = a**2 + b**2

print(result)
'''
def readfile(filename): 
    return open(filename, 'rt').read().split()

vals = readfile('rosalind_ini2.txt')

res = sum(map(lambda a: int(a)**2, vals)) # deci lambda e functie folosita, si vals e valoarea
#map creeaza o secventa cu toate aceste valori care ies din a**2
#sum aduna toate valorile

print(res)