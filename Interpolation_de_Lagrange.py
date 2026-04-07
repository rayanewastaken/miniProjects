#L'initialization des variables et des listes:
iteration = 0
f_list = []
x_list = []
i = 0
indice_pass = False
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
while True:
    try:
        nombrePoints = int(input("Nombre des indices? "))
        break
    except ValueError:
        print("Erreur: C'est pas un nombre.")

while iteration < nombrePoints:
    condition_x = False

    try:
        x_value = int(input("Donner x"+ str(iteration) + ": "))
    except ValueError:
        print("Erreur: La valeur donnee n'est pas un nombre")

    if x_value in x_list:
        print("Erreur: La valuer deja donnee")
    else:
        if iteration>0 and x_value > x_list[iteration-1]:
            x_list.append(x_value)
            condition_x = True
        elif iteration == 0:
            x_list.append(x_value)
            condition_x = True
        else:
            print("Erreur: Les valeurs doivent etre donnee d une magniere croissante")

    if condition_x == True:
        try:
            f_value = int(input("Donner f(x" + str(iteration) + "): "))
        except ValueError:
            print("Erreur: La valeur donnee n'est pas un nombre")
        f_list.append(f_value)
        iteration = iteration+1
    else:
        pass

X = int(input("Calculer a quelle X? "))
interpolation_Lagrange(x_list,f_list,X)

