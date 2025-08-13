from flask import Flask, request, jsonify
from transformers import pipeline
import langid

app = Flask(__name__)

# Dictionnaire des codes langues pour NLLB
LANG_CODES = {
    "Français": "fra_Latn",
    "Anglais": "eng_Latn",
    "Allemand": "deu_Latn",
    "Espagnol": "spa_Latn",
    "Italien": "ita_Latn",
    "Arabe": "arb_Arab"
}

# Pipelines
nllb_translator = pipeline("translation", model="facebook/nllb-200-distilled-600M")
en_ar_translator = pipeline("translation_en_to_ar", model="Helsinki-NLP/opus-mt-en-ar")

@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()
    text = data.get("text", "")
    src_lang = data.get("src_lang", "")
    tgt_lang = data.get("tgt_lang", "")

    if not text or not src_lang or not tgt_lang:
        return jsonify({"error": "Champs manquants"}), 400

    # Cas spécial : si la langue cible est Arabe
    if tgt_lang == "Arabe":
        if src_lang != "Anglais":
            return jsonify({"error": "Le modèle EN->AR ne traduit que depuis l'anglais"}), 400
        translation = en_ar_translator(text)
        translated_text = translation[0]['translation_text']
    else:
        src_code = LANG_CODES.get(src_lang)
        tgt_code = LANG_CODES.get(tgt_lang)
        if not src_code or not tgt_code:
            return jsonify({"error": "Langue non supportée"}), 400
        translation = nllb_translator(text, src_lang=src_code, tgt_lang=tgt_code)
        translated_text = translation[0]['translation_text']

    return jsonify({"translated_text": translated_text})

if __name__ == "__main__":
    app.run(debug=True)
