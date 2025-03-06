from deep_translator import GoogleTranslator

# Text to be translated
text = "ich bin ein Berliner"

# Translate from Spanish to English
translated_text = GoogleTranslator(source='auto', target='en').translate(text)

# Print the translated text
print(f"Original text: {text}")
print(f"Translated text: {translated_text}")
