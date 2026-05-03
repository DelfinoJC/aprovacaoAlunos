def lerNota(mensagem):
    while True:
        nota = float(input(mensagem))
        
        if 0 <= nota <= 10:
            return nota
        else:
            print("Nota inválida! Digite um valor entre 0 e 10.")


n1 = lerNota("Digite a primeira nota: ")
n2 = lerNota("Digite a segunda nota: ")
aulas = int(input("Digite o número total de aulas: "))
presencaAulas = int(input("Digite quantas aulas o aluno compareceu: "))


media = (n1 + n2) / 2
frequencia = (presencaAulas / aulas) * 100

resultadoAlunos = []

aluno = {
        "nota1": n1,
        "nota2": n2,
        "frequencia": frequencia,
        "media": media
    }


def verificarAprovacao(media, frequencia):

    if media >= 7 and frequencia >= 75:
        resultadoAlunos.append({**aluno, "resultado": "Aprovado"})

    elif media >= 5 and media < 7 and frequencia >= 75:
        resultadoAlunos.append({**aluno, "resultado": "Recuperação"})

    elif media < 5 and frequencia < 75:
        resultadoAlunos.append({**aluno, "resultado": "Reprovado"})


verificarAprovacao(media, frequencia)
verificarAprovacao(5,80)
verificarAprovacao(8,70)
verificarAprovacao(4,60)
verificarAprovacao(9,90)
verificarAprovacao(6,80)
verificarAprovacao(7,74)
verificarAprovacao(7,75)
verificarAprovacao(4,80)
verificarAprovacao(8,60)
verificarAprovacao(5,70)
verificarAprovacao(6,74)
verificarAprovacao(6,76)
verificarAprovacao(7,80)
verificarAprovacao(5,60)
verificarAprovacao(8,85)
verificarAprovacao(9,90)

print(", ".join(map(str, resultadoAlunos)))