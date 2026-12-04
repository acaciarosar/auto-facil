
import ollama
import re
from pathlib import Path


# Localiza o arquivo de agendamentos na pasta do projeto
PASTA_PROJETO = Path(__file__).resolve().parent
ARQUIVO_AGENDAMENTOS = PASTA_PROJETO / "agendamentos.txt"


# Consulta os horários livres
def ver_horarios_livres():

    horarios = ["08:00", "10:00", "14:00", "16:00"]
    horarios_reservados = set()

    if ARQUIVO_AGENDAMENTOS.exists():

        with open(ARQUIVO_AGENDAMENTOS, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:

                resultado = re.search(
                    r"Horário:\s*(\d{2}:\d{2})",
                    linha
                )

                if resultado:
                    horarios_reservados.add(resultado.group(1))

    horarios_livres = [
        horario for horario in horarios
        if horario not in horarios_reservados
    ]

    return horarios_livres


# Valida o horário identificado pelo Qwen
def validar_horario(mensagem, horario):

    if not re.fullmatch(r"\d{2}:\d{2}", horario):
        return False

    hora, minuto = map(int, horario.split(":"))

    if hora > 23 or minuto > 59:
        return False

    padroes = [
        rf"\b0?{hora}\s*:\s*{minuto:02d}\b",
        rf"\b0?{hora}\s*h\s*{minuto:02d}\b",
    ]

    if minuto == 0:
        padroes.extend([
            rf"\b0?{hora}\s*h\b",
            rf"\b0?{hora}\s+horas?\b",
        ])

    return any(
        re.search(padrao, mensagem, re.IGNORECASE)
        for padrao in padroes
    )


# Instruções para o Qwen
PROMPT = """Você extrai horários de mensagens.

Regras:
1. Se encontrar um horário na mensagem, responda somente com o horário no formato HH:MM (24h).
2. Se não encontrar nenhum horário, responda somente SEM_HORARIO.
3. Nunca invente ou suponha um horário.
4. Não escreva nenhuma explicação ou texto adicional.

Exemplos:
"Quero marcar às 9h" -> 09:00
"Pode ser 15h30?" -> 15:30
"Quero uma revisão às 14 horas" -> 14:00
"Quero agendar uma revisão para meu carro." -> SEM_HORARIO
"""


# Controle do limite de três tentativas
tentativas = 0
limite_tentativas = 3

print("Bem-vindo à oficina Auto Fácil!")
print("Vamos encontrar um horário para sua revisão.\n")


# Atendimento ao cliente
while tentativas < limite_tentativas:

    mensagem = input("Informe o horário desejado: ")

    # Comunicação com o Qwen e tratamento de erros
    try:

        resposta = ollama.chat(
            model="qwen2.5:1.5b",
            messages=[
                {"role": "system", "content": PROMPT},
                {"role": "user", "content": mensagem},
            ],
        )

        horario = resposta["message"]["content"].strip()

    except Exception as erro:

        print("\nNão foi possível comunicar com o assistente de IA.")
        print("Verifique se o Ollama está funcionando e tente novamente.")
        print("Detalhes técnicos:", erro)
        break

    # Verifica se o horário foi identificado corretamente
    if not validar_horario(mensagem, horario):

        tentativas += 1
        print("\nNão consegui identificar um horário na sua mensagem.")

    else:

        # Consulta os horários livres atualizados
        horarios_livres = ver_horarios_livres()

        # Verifica se o horário solicitado está disponível
        if horario not in horarios_livres:

            tentativas += 1
            print("\nO horário solicitado não está disponível:", horario)
            print("Horários livres:", horarios_livres)

        else:

            print("\nHorário disponível:", horario)
            print("\nResumo do agendamento:")
            print("Horário solicitado:", horario)

            # Controle de três respostas na confirmação
            tentativas_confirmacao = 0
            limite_confirmacao = 3
            agendamento_finalizado = False

            while tentativas_confirmacao < limite_confirmacao:

                confirmacao = input(
                    "\nConfirmar agendamento? (S/N): "
                ).strip().upper()

                if confirmacao == "S":

                    with open(
                        ARQUIVO_AGENDAMENTOS, "a", encoding="utf-8"
                    ) as arquivo:

                        arquivo.write(f"Horário: {horario}\n")

                    print("\nAgendamento confirmado e salvo com sucesso!")
                    agendamento_finalizado = True
                    break

                elif confirmacao == "N":

                    print("\nAgendamento cancelado. Nenhum dado foi salvo.")
                    agendamento_finalizado = True
                    break

                else:

                    tentativas_confirmacao += 1
                    restantes = limite_confirmacao - tentativas_confirmacao

                    print("\nResposta inválida. Digite S ou N.")

                    if restantes > 0:
                        print(f"Você tem mais {restantes} tentativa(s).")

            if not agendamento_finalizado:
                print("\nLimite de respostas inválidas atingido.")
                print("Agendamento encerrado sem salvar os dados.")

            break

    restantes = limite_tentativas - tentativas

    if restantes > 0:
        print(f"Você ainda tem {restantes} tentativa(s).\n")


# Encerramento após três tentativas malsucedidas
if tentativas == limite_tentativas:

    print("\nVocê atingiu o limite de três tentativas.")
    print("Não foi possível concluir o agendamento.")
    print("Obrigado por entrar em contato com a Auto Fácil!")
