import telebot
import requests
import random

TOKEN = '8337332416:AAFfCmoA_e8byBVKtzwch48aHGJpqRK3uAE'
name = ''
energy = 50
joy = 50
money = 50
health = 50

bot = telebot.TeleBot(token=TOKEN)


@bot.message_handler(commands=['start'])
def start_message(message):
  bot.reply_to(message, 'Привет я твой таммагочи, как ты меня назовешь?')
  bot.register_next_step_handler(message, name_handler)

def name_handler(message):
    global name
    name = message.text
    bot.send_message(
        message.chat.id,
        f"""
✨ Привет, *{name}*!
Теперь меня будут звать именно так. Вот список твоих возможностей:

🥣 */feed* — покормить
❗ */heal* — полечить
🎮 */play* — поиграть
🏃‍ */work* — поработать
🛏️ */sleep* — поспать и восстановить силы
😸 */cat* — увидеть случайную картинку твоего питомца
📊 */characteristic* — оценить текущее состояние твоего питомца

Чтобы начать взаимодействовать, используй одну из предложенных команд!
"""
    )


def check(message):
  if energy >= 100:
    bot.send_message(message.chat.id, f'Ваш {name} полон энергии')
  elif energy <= 10:
    bot.send_message(message.chat.id, f'Ваш {name} совсем устал')
  if joy >= 100:
    bot.send_message(message.chat.id, f'Ваш {name} очень радостный')
  elif joy <= 10:
    bot.send_message(message.chat.id, f'Ваш {name} грустный')
  if money >= 100:
    bot.send_message(message.chat.id, f'У Вашего {name} осталось достаточно денег')
  elif money <= 10:
    bot.send_message(message.chat.id, f'У Вашего {name} осталось мало денег')
  if health >= 100:
    bot.send_message(message.chat.id, f'У Вашего {name} прекрасное здоровье')
  elif health <= 10:
    bot.send_message(message.chat.id, f'Ваш {name} плохо себя чувствует проверьте его здоровье')


def feed():
  global energy, money
  energy += 10
  money -= 10


def play():
  global joy, energy
  joy += 10
  energy -= 10


def sleep():
  global energy, joy
  energy = 100
  joy -= 10


def heal():
  global health, money
  health += 10
  money -= 10


def work():
  global health, money
  health -= 10
  money += 10


@bot.message_handler(commands=['feed'])
def feed_handler(message):
  global energy, money
  feed()
  bot.reply_to(message,f'Все вы покормили, теперь энергия:{energy} монет:{money}')
  bot.send_message(message.chat.id , '😋')

@bot.message_handler(commands=['work'])
def work_handler(message):
  global energy, money
  work()
  bot.reply_to( message,f'Ваш {name} усердно поработал теперь у него здоровье:{health} монет:{money}')
  check(message)
  bot.send_message(message.chat.id , '😉')

@bot.message_handler(commands=['play'])
def play_handler(message):
  global energy, joy
  play()
  bot.reply_to(message, f'Ваш {name} поиграл, теперь{energy} :{joy}')
  check(message)
  bot.send_message(message.chat.id, '😆')

@bot.message_handler(commands=['heal'])
def heal_handler(message):
  global health, money
  heal()
  bot.reply_to(message, f'{health} {money}')
  check(message)
  bot.send_message(message.chat.id, '🤒')

@bot.message_handler(commands=['sleep'])
def sleep_handler(message):
  global energy, joy
  sleep()
  bot.reply_to(message, f'{energy} {joy}')
  check(message)
  bot.send_message(message.chat.id, '😴')

@bot.message_handler(commands=['characteristic'])
def characteristic_handler(message):
  bot.send_message(message.chat.id, f'энергия:{energy}, здоровье:{health}, счастье:{joy}, деньги:{money}')

@bot.message_handler(commands=['cat'])
def cat_handler(message):
  response = requests.get("https://cataas.com/cat")
  if response.status_code != 200:
    bot.send_message(message.chat.id, 'Произошла ошибка')
  bot.send_photo(message.chat.id, response.content)

@bot.message_handler(commands=['lottery'])
def lottery_handler(message):
    global money, health
    result = random.randint(-10, 10)
    money += result
    health -= abs(result)//2
    bot.send_message(message.chat.id, f'Вы выиграли {result} монет! Ваше здоровье уменьшилось на {abs(result)//2}.')

@bot.message_handler(content_types=['text'])
def text_handler(message):
  bot.send_message(message.chat.id, 'Я не знаю такую команду, попробуйте снова')
print('hello')

bot.polling()