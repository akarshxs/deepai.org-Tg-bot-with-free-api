# 🤖 DeepAI Multi-Model Telegram Bot

Welcome to the **DeepAI Multi-Model Telegram Bot** — a powerful and versatile AI-driven Telegram bot that leverages DeepAI’s cutting-edge APIs to offer a suite of advanced image and text manipulation features, all accessible right from your favorite chat platform!


## 🚀 Overview

This Telegram bot integrates multiple DeepAI models into a single, seamless user experience. With a clean and interactive interface powered by Telegram inline keyboards, users can easily select from various AI models, send prompts or images, and receive AI-enhanced results directly in their chat.

Whether you want to generate images from text prompts, remove backgrounds, upscale photos, or apply creative filters like Studio Ghibli style, this bot has got you covered.


## 🎨 Features

- **Multi-Model AI Integration:**  
  Supports 10+ DeepAI models, including:
  - Text to Image generation
  - Background Removal
  - AI Headshot Generation
  - Image Colorization
  - AI Selfie Generation
  - Super Resolution Enhancement
  - Waifu2x Anime-style Upscaling
  - Studio Ghibli Artistic Filters
  - Creative Upscaling
  - Zoom Out Effect
  
- **Intuitive Inline Keyboard UI:**  
  Users select the desired AI model via inline buttons, making the experience smooth and interactive.

- **Welcome Experience:**  
  On `/start`, users receive a random welcome image with a warm greeting, followed by the model selection menu.

- **Image and Text Handling:**  
  Handles both image uploads and text prompts intelligently based on the selected model.

- **Direct AI Responses:**  
  AI-generated images are sent directly to the user, ensuring fast and convenient access to results.

- **Stateful Interaction:**  
  Remembers each user’s selected model for context-aware processing.


## 📸 Supported AI Models and Use Cases

| Model Name              | Description                                  | Input Type    |
|-------------------------|----------------------------------------------|---------------|
| Text2Image              | Generate images from textual prompts          | Text          |
| Background Remover      | Remove background from images                  | Image         |
| AI Headshot Generator   | Create professional headshot-style portraits  | Image         |
| Image Colorizer         | Automatically colorize black & white photos   | Image         |
| AI Selfie Generator     | Generate AI-enhanced selfies                    | Image         |
| Super Resolution        | Enhance image resolution and clarity           | Image         |
| Waifu2x                 | Anime-style image upscaling                     | Image         |
| Studio Ghibli Style     | Apply Studio Ghibli anime art filter            | Image         |
| Creative Upscale        | Artistic image upscaling                         | Image         |
| Zoom Out                | Create zoom out effect on images                | Image         |


## 🛠️ Installation and Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/deepai-telegram-bot.git
   cd deepai-telegram-bot
````

2. **Create a Python virtual environment (optional but recommended)**

   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. **Install required dependencies**

   ```bash
   pip install pyTelegramBotAPI requests
   ```

4. **Get your API keys**

   * **Telegram Bot Token:** Create a bot via [BotFather](https://t.me/BotFather) on Telegram.
   * **DeepAI API Key:** Sign up at [DeepAI](https://deepai.org/) and get your free API key.

5. **Configure the bot**

   Replace placeholders in the script with your actual API keys:

   ```python
   TELEGRAM_BOT_TOKEN = 'YOUR_TELEGRAM_BOT_TOKEN'
   DEEPAI_API_KEY = 'YOUR_DEEPAI_API_KEY'
   ```

6. **Run the bot**

   ```bash
   python bot.py
   ```

---

## 📝 Usage

* Start a conversation with your bot on Telegram.
* Type `/start` to receive a welcome image and model selection menu.
* Tap the inline button of the AI model you want to use.
* Send a text prompt (if you chose Text2Image) or an image (for other models).
* Receive your AI-processed image right inside Telegram!

---

## 💡 Customization

* **Welcome Images:** Update the `WELCOME_IMAGES` list with your own URLs for personalized greetings.
* **Add More Models:** Extend `deepai_models` dictionary with new DeepAI endpoints.
* **Enhanced State Management:** Integrate databases for persistent user states.
* **Error Handling:** Add more robust error responses for a smoother UX.

---

## ⚠️ Limitations

* This bot relies on DeepAI’s free tier, which may have rate limits.
* Image processing time depends on DeepAI’s API response speed.
* User sessions are stored in memory and reset on bot restart.

---

## 🙏 Acknowledgments

* Thanks to [DeepAI](https://deepai.org/) for providing powerful AI APIs.
* Thanks to [pyTelegramBotAPI](https://github.com/eternnoir/pyTelegramBotAPI) for making Telegram bot development easy.

---

## 📬 Contact / Support

For any questions, issues, or suggestions, feel free to open an issue or contact me at [[your-email@example.com](mailto:your-email@example.com)].

---

## ⭐️ Contribute

Pull requests and suggestions are always welcome. Help improve this bot by contributing!

---

# Enjoy your AI-powered Telegram experience! 🤖✨

```
