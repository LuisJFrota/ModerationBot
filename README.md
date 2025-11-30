# 🤖 Discord Moderation Bot — README

Um bot Discord desenvolvido em Python utilizando **discord.py**, com sistema de moderação baseado em palavras proibidas, envio de mensagens automáticas e suporte a comandos personalizados.

---

## 📌 **Descrição Geral**
Este bot oferece funcionalidades essenciais para um servidor Discord, incluindo:

- Moderação automática com filtragem de palavras proibidas
- Mensagem de boas-vindas para novos membros
- Comando básico (`*ping`)
- Registro de logs detalhados em arquivo
- Arquitetura simples e extensível

---

## 📁 **Estrutura do Projeto**
```
project/
│
├── bot.py                # Arquivo principal
├── .env                  # Variáveis de ambiente
├── bot.log               # Log das atividades do bot
├── prohibited.txt        # Lista de palavras proibidas
│
└── utils/
    ├── __init__.py
    └── moderation.py     # Função de filtro de conteúdo
```

---

## ⚙️ **Tecnologias Utilizadas**
- Python 3.10+
- discord.py
- python-dotenv
- Logging

---

## 🔐 **Configuração (.env)**
Crie um arquivo `.env` com:
```
DISCORD_TOKEN=SEU_TOKEN_AQUI
```
Substitua pelo token do bot criado no **Discord Developer Portal**.

---

## 🛡️ **Sistema de Moderação**
O bot utiliza o arquivo `prohibited.txt` para filtrar mensagens.

Exemplo de conteúdo:
```
palavra1
ofensa
aquilo
```

Quando uma mensagem contém uma palavra proibida:
- A mensagem é deletada
- O usuário recebe um aviso no canal

### 🔍 Função utilizada (utils/moderation.py)
```python
def load_prohibited_words(filepath="prohibited.txt"):
    prohibited_words = []
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            for line in file:
                word = line.strip().lower()
                if word:
                    prohibited_words.append(word)
    except FileNotFoundError:
        print(f"Arquivo {filepath} não encontrado.")
    return prohibited_words
```

---

## 🚀 **Executando o Bot**
No terminal, execute:
```
python bot.py
```
O bot iniciará automaticamente e você verá algo como:
```
Logged in as BotName - 123456789012345
------
```

---

## ✨ **Funcionalidades do Bot**

### 🔹 Boas-vindas automáticas
Quando um membro entra:
```python
@bot.event
async def on_member_join(member):
    await member.send(f'Welcome to the server, {member.name}!')
```

### 🔹 Moderação de mensagens
```python
for word in load_prohibited_words():
    if word in message.content.lower():
        await message.delete()
        await message.channel.send(
            f'{message.author.mention}, your message contained a prohibited word and was removed.'
        )
        return
```

### 🔹 Resposta automática a "hello"
```python
if 'hello' in message.content.lower():
    await message.channel.send(f'Hello, {message.author.mention}!')
```

### 🔹 Comando: *ping
```python
@bot.command()
async def ping(ctx):
    await ctx.send('Pong!')
```

---

## 📓 **Logs**
Todas as atividades do bot são registradas em `bot.log`:
```
handler = logging.FileHandler(filename='bot.log', encoding='utf-8', mode='w')
```

---

## 📌 **Futuras Melhorias Sugeridas**
- Sistema de strikes (advertências progressivas)
- Ban automático após X violações
- Whitelist e blacklist de canais
- Comandos administrativos (mute, kick, ban)
- Cache de palavras proibidas para otimizar performance
- Sistema de logs via webhook

---

## 📄 **Licença**
Código aberto para uso e estudo.

---

## ✒️ **Autor**
Projeto desenvolvido por **Luis FT**.

