from googletrans import Translator

translator = Translator()

text = input("Enter text: ")

translated = translator.translate(text, src='en', dest='ta')

print("Translated Text:", translated.text)