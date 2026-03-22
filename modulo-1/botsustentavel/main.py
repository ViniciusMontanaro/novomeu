import discord
from discord.ext import commands
import random
import requests
import token

#configurar os intents para o bot
intents = discord.Intents.default()
intents.message_content = True

#criando o bot
bot = commands.Bot(command_prefix="$", intents=intents)

#dicionário de decomposição
tempo_de_decomposiçao = {"plastico": "100 a 1000 anos", "papel": "2 a 6 semanas", "vidro": "1 milhão de anos", "metal": "50 a 200 anos", "organico": "1 a 6 meses"}

dicas_de_reciclagem = ["Separe o lixo reciclável do orgânico", "Lave os recipientes antes de reciclar", "Evite usar sacolas plásticas", "Compre produtos com embalagens recicláveis", "Doe itens que você não usa mais"]

dicas_de_cada_material = {"plastico" : "Reciclavel: lixeira azul.","papel" : "Reciclavel: lixeira azul.", "vidro" : "Reciclavel: lixeira azul.", "metal" : "Reciclavel: lixeira amarela.", "organico" : "Reciclavel: lixeira verde."}
# evento para quando o bot estiver pronto
@bot.event
async def on_ready():
    print(f'Bot Logado como {bot.user} (ID:{bot.user.id})')
    print("o bot ecológico está pronto para ajudar!")
@bot.command('help')
async def help(ctx):
    '''Comando para mostrar os comandos disponíveis.'''
    mensagem = ("**Comandos disponíveis:**\n"
                "`$decomposicao <material>` - Mostra o tempo de decomposição de um material.\n"
                "`$dicas` - Mostra dicas de reciclagem.\n"
                "`$reciclagem <material>` - Mostra dicas de reciclagem para um material específico.\n")
    await ctx.send(mensagem)

@bot.command('recycle')
async def recycle(ctx, material: str):
    '''Comando para mostrar dicas de reciclagem para um material específico.'''
    material = material.lower()
    if material in dicas_de_cada_material:
        dica = dicas_de_cada_material[material]
    elif material in tempo_de_decomposiçao:
        await ctx.send(f"Tempo de decomposição para {material}: {tempo_de_decomposiçao[material]}")
    else:
        await ctx.send("Desculpe, não tenho informações sobre esse material. Tente outro.")
                       
bot.run(token.TOKEN)