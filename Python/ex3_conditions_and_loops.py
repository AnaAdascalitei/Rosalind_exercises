def readfile(filename): 
    return open(filename, 'rt').read().split()

s = readfile('rosalind_ini4.txt')
a, b = map(int,s)
sol = 0

while a <= b :
    if a%2 == 1:
        sol +=a
    a +=1
        
print(sol)