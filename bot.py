import vk_api
from random import choice, randrange
from vk_api.longpoll import VkLongPoll, VkEventType

TOKEN = "vk1.a.gZk27MT8z7RW55sozMhfTkmj7Uk1wmKxrt_6w0Sj8a4mbmjQATj4i9IDhhR--JGKGfKxexn2f_exJWoXN5ZcZWP5ZZYo2hF5ufF14ACZ7kS4sOv520B_-FY7fllt33tkXLsG3eH9prNr8w4F9Yh7zFuqeOSDNo_OFH535NMIqgkOPw1jxM6x5qdjYMrj2iuwpWlyMx2-pXnK4HVWrvUrDA"
vk_session = vk_api.VkApi(token=TOKEN)

longpoll = VkLongPoll(vk_session)
vk = vk_session.get_api()

vars = ["камень", "ножницы", "бумага"]

for event in longpoll.listen():
    if event.type == VkEventType.MESSAGE_NEW and event.to_me:
        user = str(event.text).lower()
        if event.from_user and user in vars:
            bot = choice(vars)
            vk.messages.send(user_id=event.user_id, message = bot, random_id=randrange(1,10000))
            out = None
            if bot == "ножницы":
                if user == "ножницы":
                    out = "Ничья"
                elif user == "камень":
                    out = "Ты выиграл"
                else:
                    out = "Ты проиграл"
            elif bot == "бумага":
                if user == "ножницы":
                    out = "Ты выиграл"
                elif user == "бумага":
                    out = "Ничья"
                else:
                    out = "Ты проиграл"
            else:
                if user == "ножницы":
                    out = "Ты проиграл"
                elif user == "бумага":
                    out = "Ты выиграл"
                else:
                    out = "Ничья"
            vk.messages.send(user_id=event.user_id, message=out, random_id=randrange(1,10000))









