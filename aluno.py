class  aluno:
    nome =""
    nota = 0

    def mostrarsituacao(self):
        if self.nota >= 5:
            print(self.nome, "Foi aprovado")
        else:
            print(self.nome, "Foi reprovado")

a1 = aluno()
a1.nome = "Diego"
a1.nota = 1

a1.mostrarsituacao()

a2 = aluno()
a2.nome = "Matheus Pizzo"
a2.nota = 10

a2.mostrarsituacao()

a3 = aluno()
a3.nome = "Leandro"
a3.nota = 2

a3.mostrarsituacao()

a4 = aluno()
a4.nome = "Matheus Aliaga"
a4.nota = 3

a4.mostrarsituacao()

a4 = aluno()
a4.nome = "Yamil"
a4.nota = 10

a4.mostrarsituacao()

a5 = aluno()
a5.nome = "Rodrigo"
a5.nota = 9

a5.mostrarsituacao()

a6 = aluno()
a6.nome = "Jonathan"
a6.nota = 8

a6.mostrarsituacao()

a7 = aluno()
a7.nome = "Gabriel Oliveira"
a7.nota = 4

a7.mostrarsituacao()