import telebot
import random
import json
import os

bot = telebot.TeleBot('8519897125:AAF47hxHYYQAlEySD4RaTGK3jOkqCuNRG_0')

users = {}

def load_save():
    if os.path.exists('save.json'):
        with open('save.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    else:
        return {}

def save():
    with open('save.json', 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

users = load_save()

users_condition = {}
users_tasks = {}

tasks = [
    {
    'question': '''Какое из следующих утверждений является истинным высказыванием?
1) Площадь квадрата равна произведению двух его смежных сторон.
2) Диагональ трапеции делит её на два равных треугольника.
3) Если две стороны одного треугольника соответственно равны двум сторонам другого треугольника, то такие треугольники равны.
В ответ запишите номер истинного высказывания.''',
    'answer': 1,
    'hint': 'Выбери одно утверждение'
},
    {
    'question': '''Мощность постоянного тока (в ваттах) вычисляется по формуле P = I² * R, где I — сила тока (в амперах), R — сопротивление (в омах). Пользуясь этой формулой, найдите сопротивление R, если мощность составляет 180 Вт, а сила тока равна 6 А. Ответ дайте в омах.''',
    'answer': 5,
    'hint': 'Подставь значения вместо букв'
},
    {
    'question': '''У бабушки 20 чашек: 10 с красными цветами, остальные с синими. Бабушка наливает чай в случайно выбранную чашку. Найдите вероятность того, что это будет чашка с синими цветами. *В ответе запиши десятичное число*''',
    'answer': 0.5,
    'hint': 'Раздели значения "все" на нужное кол-во'
},
    {
    'question': '''Найдите значение выражения a⁸ * a¹⁷ : a²⁰ при a = 2.''',
    'answer': 32,
    'hint': 'Не спеши подставлять, попробуй сократить степени'
},
    {
    'question': '''Между какими целыми числами заключено число 110 / 13?
1) 8 и 9
2) 9 и 10
3) 10 и 11
4) 11 и 12''',
    'answer': 1,
    'hint': 'Раздели значения'
},
    {
    'question': '''Найдите значение выражения (√11 + 3)² − 6√11.''',
    'answer': 20,
    'hint': 'Вспомни формулу квадрата суммы'
},
    {
    'question': '''В фирме «Родник» стоимость (в рублях) колодца из железобетонных колец рассчитывается по формуле C = 6000 + 4100n, где n — число колец, установленных в колодце. Пользуясь этой формулой, рассчитайте стоимость колодца из 20 колец. Ответ дайте в рублях.''',
    'answer': 88000,
    'hint': 'Подставь занчения вместо букв'
},
    {
    'question': '''Какое из следующих утверждений является истинным высказыванием?
1) Всегда один из двух смежных углов острый, а другой тупой.
2) Площадь квадрата равна произведению двух его смежных сторон.
3) Все хорды одной окружности равны между собой.
В ответ запишите номер истинного высказывания.''',
    'answer': 2,
    'hint': 'Выбери одно утверждение'
},
    {
    'question': '''Найдите значение выражения 1 / 5 - 41 / 50.''',
    'answer': -0.62,
    'hint': 'Приведи к общему знаменателю'
},
    {
    'question': '''Найдите значение выражения a⁹ * a¹² / a¹⁸ при a = 4.''',
    'answer': 64,
    'hint': 'Не спеши подставлять, попробуй сократить степени'
},
]

@bot.message_handler(commands=['start'])
def start(message):
    user_id = str(message.chat.id)
    if user_id not in users:
        users[user_id] = {'all_tasks': 0, 'right_tasks': 0}
    welcome_text = f"""
Привет, {message.from_user.first_name}. Рад тебя видеть! Я - бот, готовый помочь тебе в подготовке к ОГЭ по математике. 

⚡ *Как работать:*
1. Отправь /task и получи задачу
2. Отправь ответ
3. Получи обратную связь

📝 Чтобы узнать все команды, отправь команду /help

⚠️ *Важно:* Я не заменяю основную подготовку, а лишь помогаю отрабатывать навыки. Вся ответственность в подготовке лежит на пользователе. Для актуальных заданий всегда сверяйся с официальным сайтом ФИПИ.

🛠️ *Обратная связь:*
Если вдруг заметишь баг или захочешь предложить улучшения — напиши в Google Forms (https://forms.gle/o4JZpGELbR5RwkdPA)! В будущих версиях постараюсь всё исправить.

*Удачи в подготовке!* 🚀
    """
    bot.send_message(message.chat.id, welcome_text, parse_mode='Markdown')
    
@bot.message_handler(commands=['fipi'])
def site(message):
    bot.send_message(message.chat.id, 'Открытый банк ФИПИ: https://oge.fipi.ru/bank/index.php?proj=DE0E276E497AB3784C3FC4CC20248DC0')

@bot.message_handler(commands=['help'])
def help(message):
    help_list = '''
📚 *Доступные команды:*
/start - Начать работу с ботом
/help - Показать это сообщение
/task - Получить случайную задачу
/fipi - Открыть банк заданий ФИПИ
/stats - Моя статистика
/reset - Обнулить мою статистиу
/version - Показать историю версий
'''
    bot.send_message(message.chat.id, help_list, parse_mode='Markdown')
    
@bot.message_handler(commands=['task'])
def task(message):
    
    user_id = str(message.chat.id)
    users_tasks[user_id] = random.choice(tasks)
    problem = users_tasks[user_id]
    
    bot.send_message(message.chat.id, f'''
<b>Задание:</b>
{problem['question']}

<b>Подсказка:</b>
{problem['hint']}
    ''', parse_mode='HTML')

    users_condition[user_id] = 'waiting_answer'
    
@bot.message_handler(commands=['stats'])
def stats(message):
    user_id = str(message.chat.id)
    if user_id in users:
        bot.send_message(message.chat.id, f'''*Ваша статистика:*
Всего решено задач: {users[user_id]['all_tasks']}
Правильно решённые задачи: {users[user_id]['right_tasks']}
''', parse_mode='Markdown')
    else:
        bot.send_message(message.chat.id, "У вас ещё нет статистики. Реши задачу: /task")

@bot.message_handler(commands=['reset'])
def reset(message):
    user_id = str(message.chat.id)
    if user_id in users:
        users[user_id] = {'all_tasks': 0, 'right_tasks': 0}
        save()
        bot.send_message(message.chat.id, "Ваша статистика успешна обнулена")
    else:
        bot.send_message(message.chat.id, "У вас ещё нет статистики. Реши задачу: /task")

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
*0.8* - Добавил возможность обнуления статистика (/reset)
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
        users[user_id] = {'all_tasks': 0, 'right_tasks': 0}
    
    try:
        user_answer = float(message.text)
    except ValueError:
        bot.reply_to(message, "❌ Нужно ввести число!")
        return

    if user_answer == problem['answer']:
        users[user_id]['all_tasks'] += 1
        users[user_id]['right_tasks'] += 1
        save()
        bot.reply_to(message, '✅*Верно!* Идём дальше?', parse_mode='Markdown')
    else:
        users[user_id]['all_tasks'] += 1
        save()
        bot.reply_to(message, f'❌*Неверно!* Правильный ответ: {problem["answer"]}', parse_mode='Markdown')
    
    users_condition[user_id] = None

bot.polling(none_stop=True)