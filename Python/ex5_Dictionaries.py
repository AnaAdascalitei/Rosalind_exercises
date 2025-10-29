#import os
import webbrowser

def readfile(filename): 
    return open(filename, 'rt').read().split()

s = readfile('rosalind_ini6.txt')

counts = {}

for word in s:
    if word in counts:
        counts[word] +=1
    else:
        counts[word] = 1

#print(counts) -> afiseaza tot dictionary {'numekey': value}

for key, value in counts.items():
    print(key, value)
    
with open("output.txt", "w", encoding="utf-8") as f:
    for word, count in counts.items():
        f.write(f"{word} {count}\n")
        
#os.startfile("output.txt")
webbrowser.open("output.txt") #open the file automatically