#L'initialization des variables et des listes:
iteration = 0
f_list = []
x_list = []
i = 0

#Fonctions:
def interpolation_Lagrange(xi,fi,x):
    somme = 0
    longeur = len(xi)
    for k in range(longeur):
        terme = fi[k]
        for j in range(longeur):
            if j != k:
                terme *= (x-xi[j])/(xi[k]-xi[j])
        somme += terme
    print(somme)

#Main:
nombrePoints = int(input("Nombre des indices? "))

while iteration < nombrePoints:
    x_list.append(int(input("Donner x"+ str(iteration) + ": ")))
    f_list.append(int(input("Donner f(x" + str(iteration) + "): ")))
    iteration=iteration + 1


X = int(input("Calculer a quelle X? "))
interpolation_Lagrange(x_list,f_list,X)

