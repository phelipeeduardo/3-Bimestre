class animal:
    familia = ""
    nome = ""
    localizacao = ""
    alimentacao = ""

    def bramido(self):
        print("Briiiiiiii Briiiiiii")
    def caminhar(self):
        print("PHAM PRAM PHAM PHAM CRECK PRAM.....")
    def Correr(self):
        print("BRAAM BRAAM BRAMM BRIIIIIN POFT BRAAAM")
    def molhando(self):
        print("Shua Shua glup")
    def bebendo(self):
        print("chhhhhhhhhhhhhhhhhh GLUP GLUP")

an = animal()
an.familia = "Elephantidae"
an.nome = "Elefante-da-savana"
an.localizacao = "Continemte Africa"
an.alimentacao = "Grama molhada"

print("Animal: ", an.familia, "-", an.nome, 
    "-", an.localizacao, "-", an.alimentacao, "-")
an.bramido()
an.caminhar()
an.Correr()
an.molhando()
an.bebendo()
