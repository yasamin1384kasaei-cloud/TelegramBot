import telebot
import base
import app_api

bot = telebot.TeleBot(base.TOKEN)
print("succecfull")

@bot.message_handler(commands=['start'])
def say_hello(message):
    bot.send_message(message.chat.id, text='به بات ما خوش آمدید')


@bot.message_handler(commands=['help', 'support'])
def support(message):
    bot.reply_to(message, text='برای پشتیبانی به آیدی support پیام دهید')

@bot.message_handler(commands=['news'])
def show_news(message):
    markup = telebot.types.InlineKeyboardMarkup(row_width=1)
    btn1 = telebot.types.InlineKeyboardButton(text='اخبار ورزشی', url='https://varzesh3.ir')
    btn2 = telebot.types.InlineKeyboardButton(text='اخبار عمومی', url='https://entekhab.ir')
    btn3 = telebot.types.InlineKeyboardButton(text='اخبار اقتصادی', url='https://entekhab.ir')
    markup.add(btn1, btn2, btn3)

@bot.message_handler(commands=['menu'])
def show_menu(message):
    markup = telebot.types.ReplyKeyboardMarkup(row_width=4)
    btn1 = telebot.types.KeyboardButton(text='تماس با ما')
    btn2 = telebot.types.KeyboardButton(text = 'درباره ما')
    btn3 = telebot.types.KeyboardButton(text='عضویت')
    btn4 = telebot.types.KeyboardButton(text='بازگشت')
    markup.add(btn1, btn2, btn3, btn4)

    bot.send_message(message.chat.id, text='یکی از گزینه های زیر را انتخاب کنید', reply_markup=markup)

@bot.message_handler(commands=['movies'])
def show_movie_menu(message):
    msg = bot.send_message(message.chat.id, text='آیدی فیلم را وارد کنید')
    bot.register_next_step_handler(msg, show_movie_info)

def show_movie_info(message):

    movie_id = message.text
    result = app_api.get_movie_info_by_id(movie_id)
    bot.send_message(message.chat.id, 
                text=f'title: {result[0]} / {result[-1]}')

    
@bot.message_handler(func=lambda message : True)
def response_menu(message):
    if message.text == 'تماس با ما':
        #print(message)
        email = 'support@info.com'
        mobile = '09395442912'
        info = f'email: {email} / mobile: {mobile}'
        bot.send_message(message.chat.id, text=info)

    elif message.text == 'درباره ما':
        bot.send_message(message.chat.id,
        text= 'گروه آموزشی هکر های کلاه سفید این بات راه تهیه کرده است')

    elif message.text == 'عضویت':
        temp = 'یک ماهه : عدد 1 / شش ماهه : عدد 2'
        bot.send_message(message.chat.id, text=temp)

    elif message.text == 'بازگشت':
        markup = telebot.types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, text= 'بازگشت به منوی اصلی',
                                reply_markup=markup)

if __name__ == '__main__':
    bot.infinity_polling()
