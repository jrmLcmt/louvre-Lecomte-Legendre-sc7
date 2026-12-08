type_affaire=input("Type de l'affaire actuelle : ")
def choisir_indices(type_affaire) :
    L=[]
    if type_affaire == "faux_vol" :
        L.append("I01")
        L.append("I07")
        L.append("I09")
        L.append("I10")
    elif type_affaire == "mise_en_scene" :
        L.append("I01")
        L.append("I02")
        L.append("I03")
        L.append("I04")
        L.append("I05")
        L.append("I06")
        L.append("I07")
        L.append("I08")
    else :
        L.append("I01")
        L.append("I02")
        L.append("I03")
        L.append("I04")
        L.append("I05")
        L.append("I06")
        L.append("I07")
    return L

