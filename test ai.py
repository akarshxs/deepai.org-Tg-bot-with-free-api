#made with team xox and in the complete guidance of @akarshxs|api key provided by- @akarshxs (search on IG,TG)
import telebot
from telebot import types
import requests
import os
import random

# Replace with your actual tokens
TELEGRAM_BOT_TOKEN = 'bot token here'
DEEPAI_API_KEY = '2bf2e092-c34c-4ae3-b327-9125ef1ce0a7'        

bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

# Welcome images list
WELCOME_IMAGES = [
    "https://graph.org/file/c6c9ccb29eb5fbca82206-f1440d53a2ad1ad816.jpg",
    "https://graph.org/file/e5886db8d5bdac9c10ddf-0a027c155ae70f73b2.jpg",
    "https://graph.org/file/f43b1bb62dcaf16c362ae-df5dcd5220f128cb4a.jpg"
]

# Available DeepAI models with their API endpoint suffix
deepai_models = {
    "Text2Image": "text2img",
    "Background Remover": "background-remover",
    "AI Headshot Generator": "ai-headshots",
    "Image Colorizer": "colorizer",
    "AI Selfie Generator": "ai-selfie-generator",
    "Super Resolution": "torch-srgan",
    "Waifu2x": "waifu2x",
    "Studio Ghibli Style": "studio-ghibli",
    "Creative Upscale": "creative-upscale",
    "Zoom Out": "zoom-out"
}

# Store user selected model
user_states = {}

@bot.message_handler(commands=['start'])
def start(message):
    # Send random welcome image
    welcome_img_url = random.choice(WELCOME_IMAGES)
    bot.send_photo(message.chat.id, welcome_img_url, caption="Welcome! Please select a DeepAI model below:")

    # Send inline keyboard with models
    markup = types.InlineKeyboardMarkup(row_width=2)
    for model_name in deepai_models.keys():
        markup.add(types.InlineKeyboardButton(model_name, callback_data=model_name))
    bot.send_message(message.chat.id, "Choose a model:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    model = call.data
    user_states[call.from_user.id] = model

    if deepai_models[model] == "text2img":
        bot.send_message(call.message.chat.id, f"You selected *{model}*. Please send the text prompt:", parse_mode='Markdown')
    else:
        bot.send_message(call.message.chat.id, f"You selected *{model}*. Please send an image to process:", parse_mode='Markdown')

@bot.message_handler(content_types=['photo'])
def handle_image(message):
    user_id = message.from_user.id
    model = user_states.get(user_id)

    if not model:
        bot.send_message(message.chat.id, "Please select a model first with /start.")
        return

    # Download the image sent by user
    file_info = bot.get_file(message.photo[-1].file_id)
    file_data = bot.download_file(file_info.file_path)

    temp_filename = f"temp_{user_id}.jpg"
    with open(temp_filename, 'wb') as f:
        f.write(file_data)

    try:
        with open(temp_filename, 'rb') as img_file:
            response = requests.post(
                f"https://api.deepai.org/api/{deepai_models[model]}",
                files={'image': img_file},
                headers={'api-key': DEEPAI_API_KEY}
            )
        result = response.json()
    except Exception as e:
        bot.send_message(message.chat.id, f"Error contacting DeepAI API: {e}")
        os.remove(temp_filename)
        return
    
    os.remove(temp_filename)

    output_url = result.get('output_url')
    if output_url:
        bot.send_photo(message.chat.id, output_url)
    else:
        bot.send_message(message.chat.id, f"Processing failed: {result.get('err', 'Unknown error')}")

@bot.message_handler(content_types=['text'])
def handle_text(message):
    user_id = message.from_user.id
    model = user_states.get(user_id)

    if not model:
        bot.send_message(message.chat.id, "Please select a model first with /start.")
        return

    if deepai_models[model] != "text2img":
        bot.send_message(message.chat.id, "Please send an image instead of text for this model.")
        return

    prompt = message.text
    try:
        response = requests.post(
            "https://api.deepai.org/api/text2img",
            data={'text': prompt},
            headers={'api-key': DEEPAI_API_KEY}
        )
        result = response.json()
    except Exception as e:
        bot.send_message(message.chat.id, f"Error contacting DeepAI API: {e}")
        return

    output_url = result.get('output_url')
    if output_url:
        bot.send_photo(message.chat.id, output_url)
    else:
        bot.send_message(message.chat.id, f"Processing failed: {result.get('err', 'Unknown error')}")

print("Bot is running...")

bot.infinity_polling()

