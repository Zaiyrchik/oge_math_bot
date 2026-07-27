import telebot
import random
import json
import os
from telebot import types
import requests

os.environ['HTTP_PROXY'] = ''
os.environ['HTTPS_PROXY'] = ''
os.environ['NO_PROXY'] = '*'
telebot.apihelper.proxy = {}

session = requests.Session()
session.trust_env = False

bot = telebot.TeleBot('8519897125:AAF47hxHYYQAlEySD4RaTGK3jOkqCuNRG_0')
bot.session = session

users = {}
rating_list = []

def load_save():
    if os.path.exists('save.json'):
        with open('save.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        return {}

def save():
    with open('save.json', 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

def load_tasks():
    with open('tasks.json', 'r', encoding='utf-8') as f:
        return json.load(f)
    
users = load_save()
tasks = load_tasks()

users_condition = {}
users_tasks = {}

@bot.message_handler(commands=['start'])
def start(message):
    user_id = str(message.chat.id)
    if user_id not in users:
        users[user_id] = {
    "name": message.from_user.first_name,
    "all_tasks": 0,
    "right_tasks": 0,
    "rang": "🌱 Новичок"}
        
    welcome_text = f"""
Привет, {message.from_user.first_name}. Рад тебя видеть! Я - бот, готовый помочь тебе в подготовке к ОГЭ по математике. 

⚡ *Как работать:*
1. Отправь /task и получи задачу
2. Напиши ответ
3. Получи обратную связь

📝 Чтобы узнать все команды, отправь команду /help

⚠️ *Важно:* Я не заменяю основную подготовку, а лишь помогаю отрабатывать навыки. Вся ответственность в подготовке лежит на пользователе. Для актуальных заданий всегда сверяйся с официальным сайтом ФИПИ.

*Удачи в подготовке!* 🚀
    """
    
    markup = types.InlineKeyboardMarkup()
    btn1 = types.InlineKeyboardButton('Перейти на ФИПИ', url='https://oge.fipi.ru/bank/index.php?proj=DE0E276E497AB3784C3FC4CC20248DC0')
    btn2 = types.InlineKeyboardButton('Обратная связь', url='https://forms.gle/kW3evg9Ks1TwWkpn7')
    markup.row(btn1, btn2)
    btn3 = types.InlineKeyboardButton('Отправить задание', callback_data='task')
    markup.row(btn3)
    bot.send_message(message.chat.id, welcome_text, parse_mode='Markdown', reply_markup=markup)

@bot.message_handler(commands=['help'])
def help(message):
    help_list = '''
📚 *Доступные команды:*
/start - Начать работу с ботом
/help - Показать это сообщение
/task - Получить случайную задачу
/stats - Моя статистика
/reset - Обнулить мою статистику
/rating - Показать топ 10 пользователей
/version - Показать историю версий
'''
    bot.send_message(message.chat.id, help_list, parse_mode='Markdown')

def send_task(chat_id):
    
    user_id = str(chat_id)
    users_tasks[user_id] = random.choice(tasks)
    problem = users_tasks[user_id]
    
    bot.send_message(chat_id, f'''
*Задание:*
{problem['question']}

*Подсказка:*
{problem['hint']}
    ''', parse_mode='Markdown')

    users_condition[user_id] = 'waiting_answer'
    
@bot.message_handler(commands=['task'])
def task(message):
    send_task(message.chat.id)  
    
def get_rank(right_tasks):
    if right_tasks <= 9:
        return "🌱 Новичок"
    elif right_tasks <= 24:
        return "📚 Ученик"
    elif right_tasks <= 49:
        return "⭐ Знаток"
    elif right_tasks <= 99:
        return "🏆 Мастер"
    elif right_tasks <= 199:
        return "🧠 Гений"
    elif right_tasks >= 200:
        return "👑 Легенда"
    
@bot.message_handler(commands=['stats'])
def stats(message):
    
    rank_limits = {
    "🌱 Новичок": 0,
    "📚 Ученик": 10,
    "⭐ Знаток": 25,
    "🏆 Мастер": 50,
    "🧠 Гений": 100,
    "👑 Легенда": 200
}
    rank_order = ["🌱 Новичок", "📚 Ученик", "⭐ Знаток", "🏆 Мастер", "🧠 Гений", "👑 Легенда"]
    
    user_id = str(message.chat.id)
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Показать рейтинг', callback_data='rating'))
    markup.add(types.InlineKeyboardButton('Сбросить статистику', callback_data='reset'))
    if user_id in users:
        all_tasks = users[user_id]['all_tasks']
        right = users[user_id]['right_tasks']
        rank = get_rank(right)
        current_index = rank_order.index(rank)

        if users[user_id]['all_tasks'] > 0:
            percent = round((right * 100) / all_tasks, 1)
        else:
            percent = 0
            
        if current_index < len(rank_order) - 1:
            next_rank = rank_order[current_index + 1]
            border = rank_limits[next_rank]
            ost = border - right
            
            bot.send_message(message.chat.id, f'''*Статистика пользователя {message.from_user.first_name}:*
                                     
Всего решено задач: *{all_tasks}*
Правильно решённых задач: *{right}* ({percent}%)
Ваш ранг: *{rank}* (до ранга *"{next_rank}"* осталось {ost} верных задач)
Ваше место в рейтинге: -ое
            ''', parse_mode='Markdown', reply_markup=markup)
        else:
            bot.send_message(message.chat.id, f'''*Статистика пользователя {message.from_user.first_name}:*
                                     
Всего решено задач: *{all_tasks}*
Правильно решённых задач: *{right}* ({percent}%)
Ваш ранг: *{rank}* (Вы достигли высшего ранга!)
Ваше место в рейтинге: -ое
            ''', parse_mode='Markdown', reply_markup=markup)
    else:
        bot.send_message(message.chat.id, "У вас ещё нет статистики. Реши задачу: /task")
        
def show_rating(chat_id):
    rating_list = []
    for user_id in users:
        rating_list.append({
            "name": users[user_id]["name"],
            "right_tasks": users[user_id]["right_tasks"],
            "rang": users[user_id]["rang"]
        })
    
    sorted_rating = sorted(rating_list, key=lambda x: x["right_tasks"], reverse=True)
    top_10 = sorted_rating[:10]
    
    message_text = "🏆 ТОП-10 УЧЕНИКОВ:\n\n"
    for num, user in enumerate(top_10, start=1):
        message_text += f"{num}. {user['name']} - {user['rang']} ({user['right_tasks']} верных задач)\n"
    
    bot.send_message(chat_id, message_text)

@bot.callback_query_handler(func=lambda callback: True)
def callback_message(callback):
    if callback.data == 'task':
        send_task(callback.message.chat.id)
        bot.answer_callback_query(callback.id)
    elif callback.data == 'reset':
        reset_stats(callback.message.chat.id)
        bot.answer_callback_query(callback.id)
    elif callback.data == 'rating':
        show_rating(callback.message.chat.id)

def reset_stats(chat_id):
    user_id = str(chat_id)
    if user_id in users:
        stats = users[user_id]
        if stats['all_tasks'] == 0 and stats['right_tasks'] == 0:
            bot.send_message(chat_id, "Ваша статистика уже обнулена")
        else:
            user_name = users[user_id]["name"]
            users[user_id] = {
    "name": user_name,
    "all_tasks": 0,
    "right_tasks": 0,
    "rang": "🌱 Новичок"}
            save()
            bot.send_message(chat_id, "Ваша статистика успешна обнулена")
    else:
        bot.send_message(chat_id, "У вас ещё нет статистики. Реши задачу: /task")
        
@bot.message_handler(commands=['reset'])
def reset(message):
    reset_stats(message.chat.id)
    
@bot.message_handler(commands=['rating'])
def rating(message):
    show_rating(message.chat.id)

@bot.message_handler(commands=['version'])
def site(message):
    bot.send_message(message.chat.id, '''
*История изменений:*

*0.1 - 0.3* - Создал бота, добавил стартовые команды (/start, /help, /fipi)
*0.4* - Добавил библиотеку заданий и их получение (/task)
*0.5* - Реализовал многопользовательский режим
*0.5.1* - Поменял выделение текста для более быстрой работы бота
*0.6* - Добавил систему статистики (/stats) для отслеживание прогресса (но при перезагрузке она обнуляется)
*0.7* - Улучшил сохранение статистики в JSON (теперь статистика не обнуляется)
*0.8* - Добавил возможность обнуления статистики (/reset)
*0.9* - Добавил кнопки для навигации и расширил библиотеку заданий
*1.0* - Добавил систему рангов и званий, исправил мелкие недочёты
*1.1* - Реализовал систему рейтинга (топ 10 пользователей)
''', parse_mode='Markdown')

@bot.message_handler(func=lambda message: True)
def answer(message):
    user_id = str(message.chat.id)
    
    if users_condition.get(user_id) != 'waiting_answer':
        return
    
    if user_id not in users_tasks:
        return
    
    problem = users_tasks[user_id]
    
    if user_id not in users:
        users[user_id] = {
    "name": message.from_user.first_name,
    "all_tasks": 0,
    "right_tasks": 0,
    "rang": "🌱 Новичок"}
    
    try:
        user_answer = float(message.text.replace(',', '.'))
    except ValueError:
        bot.reply_to(message, "❌ Нужно ввести число!")
        return

    if user_answer == problem['answer']:
        users[user_id]['all_tasks'] += 1
        users[user_id]['right_tasks'] += 1
        users[user_id]['rang'] = get_rank(users[user_id]['right_tasks'])
        save()
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton('Да!', callback_data='task'))
        bot.reply_to(message, '✅*Верно!* Идём дальше?', parse_mode='Markdown', reply_markup=markup)
    else:
        users[user_id]['all_tasks'] += 1
        save()
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton('Идём дальше', callback_data='task'))
        bot.reply_to(message, f'❌*Неверно!* Правильный ответ: {problem["answer"]}', parse_mode='Markdown', reply_markup=markup)
    right = users[user_id]['right_tasks']
    rank = get_rank(right)
    
    users_condition[user_id] = None

bot.polling(none_stop=True)
