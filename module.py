#exercice
classeur = {
    "positif" : [],
    "negatif" : []
}
def trier(classeur, nombre) :
    if nombre > 0 :
        classeur["positif"].append(nombre)
    else :
        classeur["negatif"].append(nombre)
    return classeur
trier(classeur, -6)
trier(classeur, 6)
trier(classeur, 4)
trier(classeur, -7)
print(classeur)

#fibonnacii
def fibonacci(n) :
    a,b=0,1
    fib =[]
    while a<n :
        fib.append(a)
        a,b = b, a+b
    return fib
fibonacci(20)