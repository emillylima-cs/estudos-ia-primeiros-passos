def perguntar_ao_claude(pergunta):
    # MOCK: finge ser a API e devolve um texto fixo
    return f"(resposta falsa) Você perguntou: {pergunta}"

pergunta = input("Sua pergunta: ")
resposta = perguntar_ao_claude(pergunta)
print(resposta)

