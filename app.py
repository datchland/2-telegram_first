import telebot
import base
import app_api

bot = telebot.TeleBot(base.TOKEN)

print('bot created ... ')

@bot.message_handler(commands=['start'])
def say_hello(message):
    bot.send_message(message.chat.id, text= 'به بات aph خوش آمدید' )


@bot.message_handler(commands=['help', 'contact'])
def support(message):
    bot.reply_to(message, text = ' در صورت نیاز به پشتیبانی با 1554 تماس بگیرید')


@bot.message_handler(commands=['news'])
def show_news(message):

    markup = telebot.types.InlineKeyboardMarkup(row_width=1)
    btn1 =  telebot.types.InlineKeyboardButton(text='اخبار ورزشی', 
                                url = 'https://varzesh3.com')
    
    btn2 =  telebot.types.InlineKeyboardButton(text='اخبار اقتصادی', 
                                url = 'https://entekhab.ir')
    markup.add(btn1, btn2)

    bot.send_message(message.chat.id, 'یکی از گزینه های زیر را انتخاب کنید',
                     reply_markup=markup)


@bot.message_handler(commands=['menu'])
def show_menu(message):
    markup = telebot.types.ReplyKeyboardMarkup()
    btn1 =  telebot.types.KeyboardButton(text='تماس با')
    
    btn2 =  telebot.types.KeyboardButton(text='درباره ما')
    btn3 =  telebot.types.KeyboardButton(text='بازگشت')

    markup.add(btn1, btn2, btn3)

    bot.send_message(message.chat.id, 'یکی از گزینه های زیر را انتخاب کنید',
                     reply_markup=markup)
    


@bot.message_handler(commands=['movie'])
def show_msg(message):
    msg = bot.send_message(message.chat.id, 'نام فیلم را وارد کنید')
    bot.register_next_step_handler(msg, show_movie_info)

def show_movie_info(message):
    movie_name = message.text

    result = app_api.get_movie_info_by_name(movie_name)
    info = f'title: {result[0]} / year: {result[1]}'
    bot.send_message(message.chat.id, info)




@bot.message_handler(func=lambda message:True)
def answer_to_other_msg(message):

    print(message)

    if message.text == 'تماس با':
        email = 'support@gmail.com'
        mobile = '09123636145'
        info = f'email: {email} / mobile: {mobile}'
        bot.send_message(message.chat.id, text=info)

    elif message.text == 'درباره ما':
        bot.send_message(message.chat.id, 
                         text='ما یک گروه آموزشی هستیم با 20 سال سابقه')

    elif message.text == 'بازگشت':
        markup = telebot.types.ReplyKeyboardRemove()

        bot.send_message(message.chat.id,' بازگشت به صفحه اصلی', 
                         reply_markup=markup)
        



if __name__ == '__main__':
    bot.infinity_polling()