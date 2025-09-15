class aluno:
    nome =""
    idade = 0

    def mostrarsituacao(self):
        if self.idade >= 18:
            print(self.idade, "Você é maior de idade")
        else:
            print(self.idade, "Você é menor de idade")

a1 = aluno()
a1.nome = "Diego"
a1.idade = 18

a1.mostrarsituacao()

a2 = aluno()
a2.nome = "Matheus Pizzo"
a2.idade = 17

a2.mostrarsituacao()

a3 = aluno()
a3.nome = "Leandro"
a3.idade = 29

a3.mostrarsituacao()

a4 = aluno()
a4.nome = "Matheus Aliaga"
a4.idade = 3

a4.mostrarsituacao()

a4 = aluno()
a4.nome = "Yamil"
a4.idade = 17

a4.mostrarsituacao()

a5 = aluno()
a5.nome = "Rodrigo"
a5.idade = 93

a5.mostrarsituacao()

a6 = aluno()
a6.nome = "Jonathan"
a6.idade = 16

a6.mostrarsituacao()

a7 = aluno()
a7.nome = "Gabriel Oliveira"
a7.idade = 45

a7.mostrarsituacao()