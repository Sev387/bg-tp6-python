import json #Impoter module JSON (slide 33)


#creation de liste de tuples (slide 32)
students = [
    (1000,"JOHN", "DOE",14,5),  #les tuples de la liste (slide 31)
    (2000,"BOB", "CARLTON",7,1), #tuple 2 (slide 31)
    (3000,"RAYANE", "SMITH",13,3)  #tuple 3 (slide 31)
]

Note_moy = 10.0 #creation d'une constante type float pour la moyenne d'admmission (slide 24) 


def B(moyenne: float) -> bool:     #fonction avec typage de retour et condition if else (slide 35, 41)

    if moyenne >= Note_moy: #comparaison : operateur relationnel >= varibale globale (34;43)
         return True #valeur bool (slide 24)
    else:
         return False #valeur bool (slide 24)



def A(students: list): #fonction avec liste en paramètre appelant B sans aucun print (slide 40)
     
     resultat =[] #liste vide pour les resultats (slide 29)

     for etudiant in students: #boucle for pour la liste des etudiants (slide 38)
          mat = etudiant[0] #accés par index au matricule (slide 24,31)
          note = float(etudiant[3]) #conversion en float pour respcter B (slide 24)
          est_admis = B(note) #appel fonction B (slide 40)

          if est_admis: #condition if sur bool de B (slide 35)
               statut ="ADMIS" #chaine de caracteres pour les etudiants admis (slide 24)
          else:
               statut="AJOURNE" #chaine de caracteres pour les etudiants admis (slide 24)

          entree = { #dictionnaire de clés demandé "mat" et "result" (slide 34)
                    
            "mat":mat,
            "result":statut
         }



          resultat.append(entree) #dictionnaire a la liste avec append() (slide 30)

     return json.dumps(resultat) #conversion en chaine JSON (slide 36)



def C(): #fonction applant B et affiche results (slide 40)
     for etudiant in students: #boucle for sur etudiant (slide 38)
          mat = etudiant[0] #matricule etudiant (slide 31)
          note = float(etudiant[3]) #moyenne en float (slide 24)

          if B(note): #appel B dans une condition (slide 35)
               mention = "ADMIS" #si admis (slide 24)
          else:
               mention = "AJOURNE" #si ajourne (slide24)

          print(f"{mat}: {mention}") #affichage (slide 18)


if __name__ == "__main__": #point d'entre principal (slide 55)
     C() #appel fonction C() (slide 40)
     resultat_json = A(students) #appel fonction A() (slide 40)
     print(resultat_json) #affichage resultat JSON (slide 36)
     

     







