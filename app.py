from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

base_conhecimento = {
    "senha": """
    Dicas para criar senhas seguras:
    • Use pelo menos 12 caracteres.
    • Misture letras, números e símbolos.
    • Não utilize datas de nascimento.
    • Ative autenticação em dois fatores.
    """,

    "pix": """
    Cuidados com golpes do PIX:
    • Confira o destinatário antes de enviar.
    • Desconfie de pedidos urgentes.
    • Nunca compartilhe códigos de verificação.
    """,

    "whatsapp": """
    Segurança no WhatsApp:
    • Ative a verificação em duas etapas.
    • Não compartilhe códigos recebidos por SMS.
    • Verifique a identidade da pessoa antes de transferir dinheiro.
    """,

    "phishing": """
    Phishing é uma tentativa de roubo de dados.

    Fique atento:
    • Links suspeitos.
    • Erros de português.
    • Promoções milagrosas.
    • Pedidos urgentes de senha.
    """
}


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    mensagem = request.json['mensagem'].lower()

    for palavra, resposta in base_conhecimento.items():
        if palavra in mensagem:
            return jsonify({
                "resposta": resposta
            })

    if "oi" in mensagem or "olá" in mensagem:
        return jsonify({
            "resposta": """
Olá! Sou o CyberEdu.

Posso ajudar com:
• Senhas
• PIX
• WhatsApp
• Phishing

Sobre qual assunto deseja aprender?
"""
        })

    return jsonify({
        "resposta": """
Não encontrei uma resposta específica.

Tente perguntar sobre:
• senha
• pix
• whatsapp
• phishing
"""
    })


if __name__ == '__main__':
    app.run(debug=True)