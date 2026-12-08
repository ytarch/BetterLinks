import discord
from dotenv import load_dotenv
load_dotenv()
import os
print("Starting bot...")
bot = discord.Client(intents=discord.Intents.all())

def searchlink(msg, typelink):

    mots=msg.split()

    link=""
    for x in mots:
        if typelink in x:
            link = x
            return link
    return ''
@bot.event
async def on_ready():
    print("Bot allumé")

@bot.event
async def on_message(message: discord.Message):
    finallink=""
    if message.content.__contains__("https://x.com/"):
        await message.edit(suppress=True)
        newmsg = message.content.replace("x.com", "vxtwitter.com")
        link=searchlink(newmsg, "https://vxtwitter.com/")
        
        finallink+="\n-# "+ link +"\n-# Lien Twitter modifié par BetterLinks grâce à vxtwitter.com"
    if message.content.__contains__("https://www.tiktok.com/"):
        await message.edit(suppress=True)
        newmsg = message.content.replace("tiktok.com", "tnktok.com")
        link=searchlink(newmsg, "https://www.tnktok.com/")
        finallink+="\n-# "+ link +"\n-# Lien Tiktok modifié par BetterLinks grâce à tnktok.com"
    channel = message.channel
    if finallink!="":
        await channel.send(finallink)
        
bot.run(os.getenv("DISCORD_TOKEN"))

