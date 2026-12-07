import json #Impoter module JSON (slide 33)

C= [ #creation liste C des comptes bancaires (slide 32)
    {"nom" : "compte1", "solde":800.0}, #compte sous forme dictionnaire (slide 32,33)
    {"nom" : "compte2", "solde":2500.0}, #compte sous forme dictionnaire (slide 32,33)
    {"nom" : "compte3", "solde":1000.0} #compte sous forme dictionnaire (slide 32,33)
]

def deposer(c: dict, somme : float): #defintion de fonction deposer (slide 40,41)
    if somme >0: #condition montant positif (slide34,35)
        c["solde"]=float(c["solde"])+float(somme)  #ajout du montant (slide 24,34)

    return json.dumps({ #conversion chaine JSON du resultat (36)
        "compte":c["nom"], #clé compte (slide 34)
        "solde": c["solde"] #clé solde (slide 34)

    })

def retirer(c: dict, somme: float):  #defintion de fonction retirer (slide 40,41)
    if somme > 0 and float(c["solde"])>=float(somme):  #condition montant et solde suffisant  (slide34,35)
        c["solde"] = float(c["solde"])-float(somme) #soustraction du montant retiré (slide 34,43)

    return json.dumps({ #conversion chaine JSON du resultat (36)
        "compte":c["nom"], #clé compte (slide 34)
        "solde": c["solde"] #clé solde (slide 34) 

    })

def afficher (c: list): #definition fonction affichage (slide 40.41)
    total =0.0 #variable locale type float (slide 24)

    for compte in c: #boucle qui parcour les comptes (slide 38)
        total += float(compte["solde"]) #cumul des soldes de chaque compte (slide 34)

    print (f"solde total : {total}") #affichage du solde total (slide 18)
    return json.dumps({"total" : total}) #retour sous forme chaine Json (slide 34)

def filtre1000(c: list): #definition fonction flitre1000 (slide 40, 41)
    compte_filtres=[] #creation liste vide (slide 29)

    for compte in c: #boucle parcour les comptes (slide 38)
        if float(compte["solde"]) >= 1000.0: #test solde sup ou egal a 1000 (slide 34,35)
            compte_filtres.append({ #ajout d'un dictionnaire dans comptes_filtres (slide 30)
                "compte":compte["nom"], #clé compte (slide 34)
                "solde": compte["solde"] #clé solde (slide 34)
            })

    return json.dumps(compte_filtres) #liste filtrée en Json (slide 36)

def trier_compte(c: list): #definition fonction trier_compte (slide 40,41)
    comptes_tries = sorted(c, key=lambda compte : float(compte["solde"]), reverse=True) #tri décroissant avec lambda et clé solde (slide 30,34,42)

    resultat_tri = [ #liste pour formater les comptes triée (slide 39,42)
        {"compte": compte["nom"], "solde": compte["solde"]} #dictionnare formaté pour chaque compte trié (slide 34)

        for compte in comptes_tries #iteration sur liste compte_tries triée ( slide 38)
    ]

    return json.dumps(resultat_tri) #liste filtrée en Json (slide 36)

if __name__ == "__main__": #point d'entre principal (slide 55)
    print("depot : ", deposer(C[0],200.)) #appel fonction deposer sur C[0] et affichage (slide 40)
    print("retrait : ", retirer(C[1],300.)) #appel fonction retirer sur C[1] et affichage (slide 40)

    print("toal Json : ", afficher(C)) #appel fonction afficher(c) et affichage (slide 40)
    print("filtre >= 1000 : ", filtre1000(C)) #appel fonction filtre1000(c) et affichage (slide 40)
    print("Tri decroissant :", trier_compte(C)) #appel fonction trier_comptes(C) et affichage (slide 40)