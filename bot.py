# Importa a biblioteca do Discord
import discord

# Importa a biblioteca de comandos
from discord.ext import commands

# Importa a biblioteca random para escolher dicas aleatórias
import random

# ============================
# CONFIGURAÇÃO DO BOT
# ============================

# Cria as permissões (intents) do bot
intents = discord.Intents.default()

# Permite que o bot leia as mensagens enviadas
intents.message_content = True

# Cria o bot com o prefixo "$"
# Exemplo: $reciclar
bot = commands.Bot(command_prefix="$", intents=intents)

# ============================
# LISTA DE DICAS DE RECICLAGEM
# ============================

# Lista contendo várias dicas de reciclagem criativa
dicas_reciclagem = [

    "🥤 Transforme garrafas PET em vasos para plantas.",

    "🪴 Utilize latas de alumínio como porta-lápis.",

    "📰 Faça papel reciclado usando folhas velhas.",

    "🛍️ Reutilize potes de vidro para guardar alimentos.",

    "🎨 Crie brinquedos usando caixas de papelão.",

    "🌱 Faça uma composteira utilizando baldes reutilizados.",

    "🕯️ Transforme potes de vidro em lindos porta-velas.",

    "📦 Use caixas de papelão para organizar objetos.",

    "🪑 Faça pequenos bancos utilizando pneus velhos.",

    "🎁 Aproveite jornais antigos para embrulhar presentes."

]

# ============================
# LISTA DE DICAS AMBIENTAIS
# ============================

# Lista contendo dicas para reduzir impactos ambientais
dicas_ambientais = [

    "💡 Apague as luzes quando sair de um ambiente.",

    "🚿 Tome banhos mais rápidos para economizar água.",

    "🚲 Sempre que possível utilize bicicleta ou caminhe.",

    "🌳 Plante árvores e cuide das áreas verdes.",

    "🛒 Utilize sacolas reutilizáveis nas compras.",

    "🥤 Evite copos e canudos descartáveis.",

    "♻️ Separe corretamente o lixo reciclável.",

    "🚰 Feche a torneira enquanto escova os dentes.",

    "🔌 Desligue aparelhos da tomada quando não estiver usando.",

    "🍃 Prefira produtos sustentáveis e reutilizáveis."

]

# ============================
# EVENTO QUANDO O BOT LIGA
# ============================

# Essa função é executada automaticamente
# quando o bot conecta ao Discord.
@bot.event
async def on_ready():

    # Mostra no terminal que o bot foi conectado
    print(f"Bot conectado como {bot.user}")

# ============================
# COMANDO $reciclar
# ============================

# Cria um comando chamado reciclar
@bot.command()

# ctx representa o contexto da mensagem
async def reciclar(ctx):

    # Escolhe uma dica aleatória da lista
    dica = random.choice(dicas_reciclagem)

    # Envia a dica para o chat
    await ctx.send(
        f"♻️ **Dica de Reciclagem Criativa:**\n\n{dica}"
    )

# ============================
# COMANDO $reduzir
# ============================

# Cria um comando chamado reduzir
@bot.command()

# Função executada quando alguém digita $reduzir
async def reduzir(ctx):

    # Escolhe uma dica aleatória
    dica = random.choice(dicas_ambientais)

    # Envia a dica ao usuário
    await ctx.send(
        f"🌎 **Como reduzir impactos ambientais:**\n\n{dica}"
    )

# ============================
# COMANDO $ajudaeco
# ============================

# Mostra todos os comandos disponíveis
@bot.command()

async def ajudaeco(ctx):

    # Envia uma mensagem explicando todos os comandos
    await ctx.send("""

🌿 **EcoBot**

Comandos disponíveis:

♻️ **$reciclar**
Mostra uma ideia criativa para reciclar materiais.

🌎 **$reduzir**
Mostra uma dica para reduzir impactos ambientais.

💚 Juntos podemos cuidar melhor do planeta!

""")

# ============================
# TOKEN DO BOT
# ============================

# Coloque aqui o Token do seu bot
bot.run("COLOQUE_SEU_TOKEN_AQUI")