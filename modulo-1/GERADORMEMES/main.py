import discord
import os
import random
from discord.ext import commands
# ‘w’ — grava dados em um arquivo, mas antes apaga todos os dados que estavam armazenados ali anteriormente;

# ‘r’ — abre um arquivo no modo somente leitura;

# ‘a’ — grava dados no final do arquivo, sem remover nada do que já estava nele;

# ‘rb’ — abre um arquivo não textual para leitura;

# ‘wb’ — abre um arquivo não textual para gravação. 
intents = discord.Intents.default()
intents.message_content = True
bot = discord.Bot(command_prefix = "$", intents=intents)
print(os.listdir("images"))
@bot.command()
async def gen_pass(ctx):  #usar random choice
    with open(f"images\{img_name}", "rb") as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

bot.run("")