'''
string with no spaces, tell our code to start at a and count until 27 => give us the word for it
and between c and d tha same thing
'''

def readfile(filename):
    return open(filename, 'rt').read().split()

s = readfile('rosalind_ini3.txt') #citest tot -> considera fiecare ca si caractere de un string, dar unde e space si terce la urmatorul e o "litera" noua
print(s)

'''
1st method
word = s[0]
a = int(s[1])
b = int(s[2])
c = int(s[3])
d = int(s[4])

print(word[a:b + 1], word[c:d + 1])
'''

'''
2nd method
word = s[0]
numbers = list(map(int, s[1:]))

a, b, c, d = numbers
'''

'''
3rd method
word = s.pop(0)
a, b, c, d=map(int, s)
'''


word, *nums = s
a, b, c, d = map(int,nums)
print(word[a:b + 1], word[c:d + 1])
