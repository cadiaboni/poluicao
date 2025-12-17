import discord
from discord.ext import commands
from  bot_logic import gen_pass
import os
import random

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='.', intents=intents)

@bot.command()
async def ajuda(ctx):
    await ctx.send('**.poluicao** - Explica o que é a poluição e como ela afeta ambiente.' \
    '** .reciclagem** - Ensina o que cada cor de lixeira reciclável significa.' \
    '** .itens** - Informa itens que podem ser jogados no lixo comum e quais devem ser reciclados.')

rec = ['**Azul** → Papel e papelão',
       '**Vermelho** → Plástico',
       '**Verde** → Vidro',
       '**Amarelo** → Metal',
       '**Marrom** → Resíduos orgânicos',
       ]
@bot.command()
async def reciclagem(ctx):
    await ctx.send(rec)

@bot.command()
async def poluicao(ctx):
    await ctx.send('*Por poluição entende-se a introdução pelo homem, direta ou indireta, de substâncias ou energia no ambiente, provocando um efeito negativo no seu equilíbrio, causando assim danos à saúde humana, aos seres vivos e aos ecossistemas.*')

it = ['**Reciclável**: Embalagens, Copos, Vidros especiais como tampa de forno micro-ondas), Frascos de remédio vazio, Potes de conserva, Cacos, Garrafas.',
      '**Não reciclável**: Óculos, Lâmpadas, Espelhos, Louças, Ampolas de remédios, Boxes Temperados, Pirex, Cerâmicas, Para-brisa de carros, Porcelanas, Tubos de TV e monitores.',
      ]
@bot.command()
async def itens(ctx):
    await ctx.send(it)

bot.run('Token')
