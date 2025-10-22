from flask import Flask, render_template, request, send_file
import urllib.request, urllib.parse, re
from gtts import gTTS
import os

app = Flask(__name__)

# قائمة موسعة من اللغات مكتوبة بالعربي
languages = {
    "العربية": "ar",
    "الإنجليزية": "en",
    "الفرنسية": "fr",
    "الألمانية": "de",
    "الإسبانية": "es",
    "الإيطالية": "it",
    "الصينية المبسطة": "zh-CN",
    "الصينية التقليدية": "zh-TW",
    "الروسية": "ru",
    "اليابانية": "ja",
    "الكورية": "ko",
    "التركية": "tr",
    "الهندية": "hi",
    "البرتغالية": "pt",
    "الهولندية": "nl",
    "السويدية": "sv",
    "الدانماركية": "da",
    "النرويجية": "no",
    "الفنلندية": "fi",
    "البنغالية": "bn",
    "الأردية": "ur",
    "التايلاندية": "th",
    "الفيتنامية": "vi",
    "الماليزية": "ms",
    "الإندونيسية": "id",
    "اليونانية": "el",
    "العبرية": "he",
    "الرومانية": "ro",
    "البولندية": "pl",
    "التشيكية": "cs",
    "السلوفاكية": "sk",
    "الأوكرانية": "uk",
    "الهنغارية": "hu"
}

def get_translation_online(word, source_lang, target_lang):
    try:
        base_url = "https://translate.google.com/m"
        params = urllib.parse.urlencode({
            "hl": "ar",
            "sl": source_lang,
            "tl": target_lang,
            "q": word
        })
        url = f"{base_url}?{params}"
        response = urllib.request.urlopen(url)
        html = response.read().decode("utf-8")
        match = re.search(r'class="result-container">([^<]+)</div>', html)
        return match.group(1) if match else "❌ لم يتم العثور على ترجمة."
    except Exception as e:
        return f"❌ خطأ أثناء الاتصال: {e}"

@app.route("/", methods=["GET", "POST"])
def home():
    translation = ""
    word = ""
    source = "ar"
    target = "en"
    audio_file = None

    if request.method == "POST":
        word = request.form["word"]
        source = request.form["source"]
        target = request.form["target"]
        translation = get_translation_online(word, source, target)

        # إنشاء ملف صوتي للترجمة
        try:
            tts = gTTS(text=translation, lang=target)
            audio_file = "static/translation.mp3"
            tts.save(audio_file)
        except Exception as e:
            audio_file = None
            translation += f"\n(⚠️ تعذر إنشاء الصوت: {e})"

    return render_template("index.html", word=word, translation=translation, languages=languages,
                           source=source, target=target, audio_file=audio_file)

@app.route("/audio")
def audio():
    return send_file("static/translation.mp3", mimetype="audio/mpeg")

if __name__ == "__main__":
    app.run(debug=True)