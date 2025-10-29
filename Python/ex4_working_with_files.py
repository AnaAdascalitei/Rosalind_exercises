def readfile(filename): 
    return open(filename, 'rt').read().splitlines()

s = readfile('rosalind_ini5.txt')

for i in range(1, len(s), 2):
    print(s[i])