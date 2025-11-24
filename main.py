import discord
from discord.ext import commands   
import logging
from dotenv import load_dotenv
import os
import random
from keep_alive import keep_alive

load_dotenv()
token = os.getenv('DISCORD_TOKEN')
keep_alive()

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

# s_role = "M"

# Verse database
verses_db = {
    "lonely": [
        {
            "text": "The Lord is close to the brokenhearted and saves those who are crushed in spirit.",
            "ref": "Psalm 34:18",
            "song": "Broken Vessels - Hillsong Worship",
            "youtubeId": "fiyYoe678yI",
        },
        {
            "text": "Never will I leave you; never will I forsake you.",
            "ref": "Hebrews 13:5",
            "song": "Another in the Fire - Hillsong UNITED",
            "youtubeId": "zmNc0L7Ac5c",
        },
        {
            "text": "Be strong and courageous. Do not be afraid or terrified because of them, for the Lord your God goes with you; he will never leave you nor forsake you.",
            "ref": "Deuteronomy 31:6",
            "song": "You Never Let Go - Matt Redman",
            "youtubeId": "NM14VZVu0og",
        },
        {
            "text": "When you pass through the waters, I will be with you; and when you pass through the rivers, they will not sweep over you.",
            "ref": "Isaiah 43:2",
            "song": "Oceans (Where Feet May Fail) - Hillsong UNITED",
            "youtubeId": "6GGFb6LcX3U",
        },
        {
            "text": "God is our refuge and strength, an ever-present help in trouble.",
            "ref": "Psalm 46:1",
            "song": "Ever Be - Bethel Music",
            "youtubeId": "BhasSpSBdEE",
        },
        {
            "text": "He reached down from on high and took hold of me; he drew me out of deep waters.",
            "ref": "Psalm 18:16",
            "song": "DEEP WATERS (PSALM 18)- Lost, Found",
            "youtubeId": "mVZwDmmZmss",
        },
    ],
    "sad": [
        {
            "text": "He will wipe every tear from their eyes. There will be no more death or mourning or crying or pain, for the old order of things has passed away.",
            "ref": "Revelation 21:4",
            "song": "Man of Sorrows - Hillsong Worship",
            "youtubeId": "LZjBJuHgXPE",
        },
        {
            "text": "For his anger lasts only a moment, but his favor lasts a lifetime; weeping may stay for the night, but rejoicing comes in the morning.",
            "ref": "Psalm 30:5",
            "song": "Graves Into Gardens (Live) - Elevation Worship",
            "youtubeId": "KwX1f2gYKZ4",
        },
        {
            "text": "The Lord is close to the brokenhearted and saves those who are crushed in spirit.",
            "ref": "Psalm 34:18",
            "song": "Speak Life - TobyMac",
            "youtubeId": "7rK6O0YtBRY",
        },
        {
            "text": "Cast your cares on the Lord and He will sustain you; He will never let the righteous be shaken.",
            "ref": "Psalm 55:22",
            "song": "Desert Road - Casting Crowns",
            "youtubeId": "g8sazOiolF8",
        },
        {
            "text": "Jesus Wept.",
            "ref": "John 11:35",
            "song": "Nothing I Hold Onto - Will Reagan & United Pursuit",
            "youtubeId": "5Fryb0Uqo4s",
        },
    ],
    "stressed": [
        {
            "text": "Cast all your anxiety on Him because He cares for you.",
            "ref": "1 Peter 5:7",
            "song": "Rest On Us - Maverick City Music",
            "youtubeId": "-zGm0WM6hhc",
        },
        {
            "text": "Come to me, all you who are weary and burdened, and I will give you rest.",
            "ref": "Matthew 11:28",
            "song": "God So Loved - We The Kingdom",
            "youtubeId": "jasoo3UDSwY",
        },
        {
            "text": "Do not be anxious about anything, but in every situation, by prayer and petition, with thanksgiving, present your requests to God.",
            "ref": "Philippians 4:6",
            "song": "It Is Well - Kristene DiMarco",
            "youtubeId": "8Wb_WD1emFQ",
        },
        {
            "text": "The Lord is my shepherd, I lack nothing.",
            "ref": "Psalm 23:1",
            "song": "Shepherd - Highlands Worship",
            "youtubeId": "Cf1rRh0M2ho",
        },
    ],
    "afraid": [
        {
            "text": "So do not fear, for I am with you; do not be dismayed, for I am your God. I will strengthen you and help you; I will uphold you with my righteous right hand.",
            "ref": "Isaiah 41:10",
            "song": "Fear Is Not My Future - Maverick City Music",
            "youtubeId": "vwua24SV4Iw",
        },
        {
            "text": "Even though I walk through the valley of the shadow of death, I will fear no evil, for you are with me; your rod and your staff, they comfort me.",
            "ref": "Psalm 23:4",
            "song": "Highlands - Hillsong UNITED",
            "youtubeId": "3ZFkFZAabfw",
        },
        {
            "text": "The Lord is my light and my salvation—whom shall I fear? The Lord is the stronghold of my life— of whom shall I be afraid?",
            "ref": "Psalm 27:1",
            "song": "Whom Shall I Fear (God of Angel Armies) - Chris Tomlin",
            "youtubeId": "qOkImV2cJDg",
        },
        {
            "text": "For the Spirit God gave us does not make us timid, but gives us power, love and self-discipline.",
            "ref": "2 Timothy 1:7",
            "song": "Spirit of the Living God - Vertical Worship",
            "youtubeId": "hPks3NQwH28",
        },
        {
            "text": "Be strong and courageous. Do not be afraid or terrified because of them, for the Lord your God goes with you; he will never leave you nor forsake you.",
            "ref": "Deuteronomy 31:6",
            "song": "You Never Let Go - Matt Redman",
            "youtubeId": "NM14VZVu0og",
        },
        {
            "text": "Can any one of you by worrying add a single hour to your life?",
            "ref": "Matthew 6:27",
            "song": "Praise You In This Storm - Casting Crowns",
            "youtubeId": "0YUGwUgBvTU",
        },
    ],
    "grateful": [
        {
            "text": "Give thanks to the Lord, for He is good; His love endures forever.",
            "ref": "Psalm 107:1",
            "song": "Gratitude - Brandon Lake",
            "youtubeId": "UoHrBNTfzIs",
        },
        {
            "text": "Rejoice always, pray continually, give thanks in all circumstances; for this is God's will for you in Christ Jesus.",
            "ref": "1 Thessalonians 5:16-18",
            "song": "Thank You Jesus for the Blood - Charity Gayle",
            "youtubeId": "nbCnh5Q2o1Y",
        },
        {
            "text": "Let them give thanks to the Lord for His unfailing love and His wonderful deeds for mankind",
            "ref": "Psalm 107:8",
            "song": "Goodness of God - Bethel Music",
            "youtubeId": "-f4MUUMWMV4",
        },
        {
            "text": "Enter His gates with thanksgiving and His courts with praise; give thanks to Him and praise His name.",
            "ref": "Psalm 100:4",
            "song": "This Is Amazing Grace - Phil Wickham",
            "youtubeId": "9UrisfM3QJA",
        },
        {
            "text": "Then one of the elders said to me, 'Do not weep! See, the Lion of the tribe of Judah, the Root of David, has triumphed.'",
            "ref": "Revelation 5:5",
            "song": "LION - Elevation Worship",
            "youtubeId": "2go_dOJVwc4",
        },
    ],
    "joy": [
        {
            "text": "'For my thoughts are not your thoughts, neither are your ways my ways,' declares the Lord. 'As the heavens are higher than the earth, so are my ways higher than your ways and my thoughts than your thoughts.",
            "ref": "Isaiah 55:8-9",
            "song": "YOUR WAY'S BETTER - Forrest Frank",
            "youtubeId": "T1LRsp8qBY0",
        },
        {
            "text": "For his anger lasts only a moment, but his favor lasts a lifetime; weeping may stay for the night, but rejoicing comes in the morning.",
            "ref": "Psalm 30:5",
            "song": "Freedom All Around - SEU Worship",
            "youtubeId": "-n7SMsFLj_g",
        },
        {
            "text": "You make known to me the path of life; you will fill me with joy in your presence, with eternal pleasures at your right hand.",
            "ref": "Psalm 16:11",
            "song": "NO LONGER BOUND - Forrest Frank",
            "youtubeId": "wCik3Y31z_s",
        },
        {
            "text": "The Lord has done great things for us, and we are filled with joy.",
            "ref": "Psalm 126:3",
            "song": "Sweetness of Freedom - Citizens",
            "youtubeId": "5vC05ndWeAo",
        },
        {
            "text": "Shout for joy to the Lord, all the earth, burst into jubilant song with music;",
            "ref": "Psalm 98:4",
            "song": "With Everything (Live) - Hillsong UNITED",
            "youtubeId": "LkCOaJ4PKBY",
        },
        {
            "text": "Rejoice in the Lord always. I will say it again: Rejoice!",
            "ref": "Philippians 4:4",
            "song": "I Thank God - Maverick City Music",
            "youtubeId": "5bOgOBFy9sE",
        },
        {
            "text": "Consider it pure joy, my brothers and sisters, whenever you face trials of many kinds,",
            "ref": "James 1:2",
            "song": "Yeshua - SEU Worship",
            "youtubeId": "OdZ0rJhSRII",
        }
    ],
    "peace": [
        {
            "text": "Therefore, since we have been justified through faith, we have peace with God through our Lord Jesus Christ",
            "ref": "Romans 5:2",
            "song": "Gratitude - Brandon Lake",
            "youtubeId": "UoHrBNTfzIs",
        },
        {
            "text": "Cast all your anxiety on him because he cares for you.",
            "ref": "1 Peter 5:7",
            "song": "Gratitude - Brandon Lake",
            "youtubeId": "UoHrBNTfzIs",
        },
        {
            "text": "The Lord bless you and keep you; the Lord make his face shine on you and be gracious to you; the Lord turn his face toward you and give you peace.",
            "ref": "Numbers 6:24-26",
            "song": "The Blessing (Live) - Elevation Worship",
            "youtubeId": "82U_weKzDFo",
        },
        {
            "text": "You make known to me the path of life; you will fill me with joy in your presence, with eternal pleasures at your right hand.",
            "ref": "Psalm 16:11",
            "song": "The Blessing (Live) - Elevation Worship",
            "youtubeId": "82U_weKzDFo",
        },
    ],
}

# debug for going online...
@bot.event
async def on_ready():
    print(f'{bot.user.name} has connected to Discord!')

# event listener for new members
# @bot.event
# async def on_member_join(member):
#     await member.send(f"{member.name} has joined the server!")

# listeners for specific keywords in messages
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    
    responses = ["Praise the Lord!", "He is King!", "Glory to God!", "Hallelujah!", "Jesus is Lord!", "God is good!", "All glory to God!", "Amen!", "Blessed be the name!", "Worthy is the Lamb!", "Holy, Holy, Holy!"]
    
    if "god" in message.content.lower():
        await message.channel.send(random.choice(responses))
    
    if "jesus" in message.content.lower():
        await message.channel.send(random.choice(responses))

    await bot.process_commands(message)

# check if the bot is responsive
@bot.command()
async def ping(ctx):
    await ctx.send('Pong!')

# command to repeat the message sent by the user
@bot.command()
async def echo(ctx, *, message: str):
    await ctx.send(message)

# command to greet the user
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hello {ctx.author.mention}!')

#role assignment and removal commands
# @bot.command()
# async def assign(ctx):
#     role = discord.utils.get(ctx.guild.roles, name= s_role)
#     if role:
#         await ctx.author.add_roles(role)
#         await ctx.send(f"{ctx.author.mention} has been assigned the {s_role} role!")
       
#     else:
#         await ctx.send(f"Role '{s_role}' not found. Please contact an administrator.")

# @bot.command()
# async def remove(ctx):
#     role = discord.utils.get(ctx.guild.roles, name= s_role)
#     if role:
#         await ctx.author.remove_roles(role)
#         await ctx.send(f"{ctx.author.mention} has been removed from the {s_role} role!")
       
#     else:
#         await ctx.send(f"Role '{s_role}' not found. Please contact an administrator.")

# @bot.command()
# @commands.has_role(s_role)
# async def secret(ctx):
#     await ctx.send(f"{ctx.author.mention}, you have access to the secret command!")

# @secret.error
# async def secret_error(ctx, error):
#     if isinstance(error, commands.MissingRole):
#         await ctx.send(f"{ctx.author.mention}, you do not have the required role to use this command.")

# sends a dm
@bot.command()
async def dm(ctx, *, message):
        await ctx.author.send(message)


# reply in same channel where the command was invoked
@bot.command()
async def reply(ctx):
    await ctx.send(f"{ctx.author.mention}, this is a reply to your message!")

@bot.command()
async def poll(ctx, *, question):
    embed = discord.Embed(title="New Poll", description = question)
    message = await ctx.send(embed=embed)
    await message.add_reaction("👍")
    await message.add_reaction("👎")

# verse command - sends a random verse and song to the user via DM
@bot.command()
async def verse(ctx, feeling: str = None):
    """Get a random verse and song based on your feeling.
    Usage: !verse <feeling>
    Feelings: lonely, sad, stressed, afraid, grateful, joy, peace
    """
    if feeling is None:
        await ctx.send("Please specify a feeling: `lonely`, `sad`, `stressed`, `afraid`, `grateful`, `joy`, or `peace`")
        return
    
    feeling = feeling.lower()
    
    if feeling not in verses_db:
        available = ", ".join(verses_db.keys())
        await ctx.send(f"Unknown feeling. Available options: {available}")
        return
    
    # Get random verse for the feeling
    verse_data = random.choice(verses_db[feeling])
    
    # Create embed for DM
    embed = discord.Embed(
        title="Scripture for You!",
        description=f"**{verse_data['text']}**",
        color=discord.Color.gold()
    )
    embed.add_field(name="Reference", value=verse_data["ref"], inline=False)
    embed.add_field(name="Song", value=verse_data["song"], inline=False)
    
    # Create YouTube iframe embed
    youtube_embed = f'https://www.youtube.com/embed/{verse_data["youtubeId"]}'
    
    # Send DM to user with embed and YouTube player
    try:
        await ctx.author.send(embed=embed)
        await ctx.author.send(youtube_embed)
    except discord.Forbidden:
        await ctx.send(f"{ctx.author.mention}, I couldn't send you a DM. Please check your privacy settings.")
        return
    
    # Delete the command message
    try:
        await ctx.message.delete()
    except discord.Forbidden:
        await ctx.send(f"{ctx.author.mention}, I don't have permission to delete messages.")

#deploy the bot to render to get the bot online and responsive to commands and events


bot.run(token, log_handler=handler, log_level=logging.DEBUG)