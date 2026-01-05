from PIL import Image, ImageDraw, ImageFont, ImageFilter
from textwrap import wrap 
import csv
import os

def page_garde(logo_path, texte, output_pdf, orientation="portrait"): #chemin du logo, texte, nom du fichier, orientation
    if orientation=="landscape":        #si c'est en paysage, en A4 avec les valeurs du format paysage
        largeur, hauteur=3508, 2480
        logo_taille=(1000,1000)
        logo_position=(1200, 500)
        texte_position=(800, 1600)
    else:
        largeur, hauteur=2480, 3508         #sinon c'est en portrait, en A4 avec les valeurs du format portrait
        logo_taille=(1000, 1000)
        logo_position=(700, 1000)           #position(gauche/droite, en haut/en bas)
        texte_position=(300,2100)

    page=Image.new("RGB", (largeur, hauteur), "lightblue")    #cree une image 

    logo=Image.open(logo_path).convert("RGB").resize(logo_taille)  #chemin du logo+couleur+taille
    page.paste(logo, logo_position)

    draw=ImageDraw.Draw(page)
    font=ImageFont.truetype("arial.ttf", 100)
    draw.text(texte_position, texte, font=font, fill="black")

    page.save(output_pdf, "PDF")   #enregistre le pdf dans le fichier nommé et il le sort en pdf

def page_classe(classe_path, texte, output_pdf, orientation="portrait"):
    if orientation=="landscape":
        largeur, hauteur=3508, 2480
        classe_taille=(3000, 1500)
        classe_position=(250,300)
        texte_position=(1000, 2000)
    else:
        largeur, hauteur=2480, 3508
        classe_taille=(2000, 2000)
        classe_position=(250, 400)
        texte_position=(600,2600)
    page=Image.new("RGB", (largeur, hauteur), "lightblue")

    classe=Image.open(classe_path).convert("RGB").resize(classe_taille)
    page.paste(classe, classe_position)

    draw=ImageDraw.Draw(page)
    font=ImageFont.truetype("comic.ttf", 150)
    draw.text(texte_position, texte, font=font, fill="white")

    page.save(output_pdf, "PDF")

def page_etudiants(csv_path, photos_folder, output_folder, orientation="portrait", show_citations=True, citations_folder=None, noir_blanc=False):
    etudiants=[]        #liste vide qui a les infos et citations des étudiants

    os.makedirs(output_folder, exist_ok=True) #crée le dossier OUTPUT si il existe pas

    with open(csv_path, newline='', encoding='utf-8') as f:                    #ouvre fichier csv, chemin vers ce fichier, newline= empêche les sauts de lignes, encoding= il lit les accents
        reader=csv.DictReader(f)                                              
        for row in reader:                                                     #pour chaque ligne du fichier, faire le code que j'ai écrit en-dessous:
            citations=""                                                       #on crée une variable vide 
            if show_citations and citations_folder:                                       #on regarde si utilisateur a demandé de voir les citations (booléen) et si il y a bien un fichier citation
                citations_path=os.path.join(citations_folder, f"{row['ID']}.txt")         #chemin vers la citation avc l'ID de l'étudiant et sa citation .txt
                if os.path.exists(citations_path):
                    with open(citations_path, encoding='utf-8') as f_cit:  
                        citations=f_cit.read() 

            student={
                "ID": row["ID"].strip(),
                "Prenom": row["Prenom"],
                "Nom": row["Nom"],
                "Delegue": int(row["Delegue"]),
                "Floutage": row["Floutage"].lower()=="true",
                "Phrase": citations
            }
            etudiants.append(student)
                

    if orientation=="portrait":
        rows, cols=5, 3             #si c'est en portrait 5 rangées de 3 colonnes
        page_size=(2480, 3508)
    else:
        rows, cols= 3, 5            #sinon en paysage, c'est 3 rangées de 5 colonnes
        page_size=(3508, 2480)

    photo_size=(300, 300)
    position_x, position_y=100, 100  #espace en haut et à gauche 
    margin=380                       #espace entre les photos

    font_name=ImageFont.truetype("times.ttf", 40)
    font_citations=ImageFont.truetype("arial.ttf", 29)

    #place les photos des etudiants
    for i in range(0, len(etudiants), rows*cols):     #boucle qui parcourt les étudiants en fonction du nombre de rangées et de colonnes pr chaque page
        page=Image.new("RGB", page_size, "lightblue")
        draw=ImageDraw.Draw(page)
        block=etudiants[i:i+rows*cols]                 #prends que le nbr d'étudiants indiqué pr une page(le max possible)

        for idx, etudiant in enumerate(block):            #deuxième boucle qui parcourt les etudiants de cet page(bloc)
            col= idx % cols                     #calcul ds quelle colonne on place la photo (% = reste du quotient)        
            row= idx // cols                    #calcule ds quelle ligne on place la photo (// = quotient)
            x=position_x + col*(photo_size[0] + margin) + 200
            y=position_y + row*(photo_size[1] + margin)

            photo_path=os.path.join(photos_folder, f"{etudiant['ID']}.jpeg")    #chemin vers la photo
            
            photo=Image.open(photo_path).resize(photo_size)
            
            #option afficher les étudiants noir/blanc
            if noir_blanc:
                photo=photo.convert("L").convert("RGB") #L= mode noir et blanc

            #option flouter élève
            if etudiant["Floutage"]:
                photo=photo.filter(ImageFilter.BoxBlur(5))     #BoxBlur= floute l'image


            page.paste(photo, (x,y)) #colle les photos

            #ecrire nom et prenom
            draw.text((x, y + photo_size[1] + 10),     #positionne le texte juste sous la photo
                      f"{etudiant['Prenom']} {etudiant['Nom']}",    
                      font=font_name, fill='black')
            
            if show_citations and etudiant["Phrase"]:   
                lignes=wrap(etudiant["Phrase"], width=33)   ##wrap= pour couper la phrase, avec width=40, carctère max par ligne c'est 40
                decalage_y=y+photo_size[1]+60               #calcul la position de la première ligne, y=position vertical dla photo, photosize= hauteur de la photo, 60=espace
                for ligne in lignes:
                    draw.text((x, decalage_y), ligne, font=font_citations, fill='darkblue') #ecrit le texte
                    decalage_y+=34      #espace entre les lignes du texte 
                
        output_path=os.path.join(output_folder, f"page_etudiant_{i // (rows * cols)}.pdf") #chemin pr la sortie du pdf, (row et cols...=numérote les pages)
        page.save(output_path, "PDF")     