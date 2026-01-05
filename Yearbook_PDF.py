from Yearbook_pages import page_garde, page_classe, page_etudiants
import fitz #pour fusionner les pages pdf, c'est PyMUPDF 
import os

paysage=False
orientation="landscape" if paysage else "portrait"

page_garde(
    logo_path="SUPINFO_LOGO_NOIR.jpg",
    texte="Bachelor 1 - SUPINFO Paris - 2025-2026",
    output_pdf="page_garde.pdf", #nom du fichier
    orientation=orientation #c'est portrait à part si on active option paysage 
)

page_classe(
    classe_path="photoClasse.png",
    texte="B.Sc.1 2025-2026",
    output_pdf="page_classe.pdf",
    orientation=orientation
)

page_etudiants(
    csv_path="page_etudiants.csv",
    photos_folder="images",
    output_folder="OUTPUT",
    citations_folder="citations",
    noir_blanc=False,
    show_citations=False,
    orientation=orientation
)

def fusionner_pdf(fichiers_pdf, Yearbook):
    fusion=fitz.open() #créer un pdf vide
    for fichier in fichiers_pdf:
        doc=fitz.open(fichier) #ouvrir les pages 
        fusion.insert_pdf(doc)#copie toutes les pages dans le pdf final
    fusion.save(Yearbook)

fichiers_pdf = [
    "page_garde.pdf",
    "page_classe.pdf",
    "OUTPUT/page_etudiant_0.pdf",
    "OUTPUT/page_etudiant_1.pdf"
]

fusionner_pdf(fichiers_pdf,"Yearbook.pdf")

os.startfile("Yearbook.pdf") #ouvre pdf (os=que pour windows)