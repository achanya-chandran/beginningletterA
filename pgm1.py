f = open("pgm1.txt","r")
l = []
for text in f:
    print(text)
    result = text.split()
    print(result)
    
    for i in result:
        if i.lower().startswith("a"):
            l.append(i)
    print(l)
    length = len(l)
    print(length)
f1 = open("outputfile.txt","w")
for x in l:
    print(x)
    f1.write(x+"\n")
f1.close()

    