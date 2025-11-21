import os
from PyPDF2 import PdfMerger


def merge_pdfs(pdf1, pdf2, output_path, output_name):
	

	merger=PdfMerger()

	merger.append(pdf1)
	merger.append(pdf2)

	
	output=os.path.join(output_path, output_name)


	merger.write(output)
	
	merger.close()

	print('Les fichiers ont été fusinonnés.')

def checkformat(output_name):

	l=list(output_name)
	l1=['.','p','d','f']
	
	if len(l) < 4 :
		
		output_name = output_name + ".pdf"
  
	n=len(l)
	for i in range(4):
		if not l[n-1-i]==l1[3-i]:
			output_name = output_name + ".pdf"
			break


def checkname(output_name, output_path):
	
	l=list(output_name)
	l1=['.','p','d','f']
	n=len(l)

	if len(l) < 4 :
		
		output_name = output_name + ".pdf"
  
	else :
		for i in range(4):
			if not l[n-1-i]==l1[3-i]:
				output_name = output_name + ".pdf"
				break

	output_adress = output_path + "\\" + output_name


	while os.path.exists(output_adress):
		
		output_name=input("Un fichier portant le même nom existe déjà, entrer un nouveau nom pour le fichier de sortie:")
		checkformat(output_name)


def checkfile(file):
	
	l=list(file)
	l1=['.','p','d','f']
	
	if len(l) < 4 :
		
		file = file + ".pdf"
  
	n=len(l)
	for i in range(4):
		if not l[n-1-i]==l1[3-i]:
			file = file + ".pdf"
			break	


	while not os.path.exists(file):

		file = input("Erreur : Le fichier '{file}' n'existe pas. Chemin du fichier :")

def checkdir(output_path):

	if not os.path.exists(output_path):
		
		os.makedirs(output_path)


def ask_args() :

	pdf1=input("chemin du premier fichier:")
	
	checkfile(pdf1)

	pdf2=input("chemin du second fichier:")

	checkfile(pdf2)

	output_path=input("chemin du dossier de sortie:")

	checkdir(output_path)

	output_name=input("nom du fichier de sortie:")
	
	checkname(output_name, output_path)


	
	merge_pdfs(pdf1, pdf2, output_path, output_name)


ask_args()

