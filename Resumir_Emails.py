import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv() 

import os
from groq import Groq

client = Groq()

def resumidor_de_emails(lista_de_emails):
    lista_de_resumos = []
    for numero, email in enumerate(lista_de_emails):
        resposta = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[
                {
                    "role": "user",
                    "content": f"Vou te mandar um corpo de um email e quero que você resuma ele em 1 linha, passando o intuito do email. Segue o email: {email}"
                }
            ]
        )
        texto_resumido = resposta.choices[0].message.content

        print(f"E-mail {numero + 1}: {texto_resumido}")
        lista_de_resumos.append(f"E-mail {numero + 1}: {texto_resumido}")

    return lista_de_resumos


emails_para_teste = [
    "Olá equipe, a reunião de alinhamento do projeto foi adiada para amanhã às 14h na sala 3.",
    "Parabéns! Sua compra do teclado mecânico foi confirmada e o produto já está a caminho."
]

lista_de_resumos = resumidor_de_emails(emails_para_teste)

