from tkinter.filedialog import askopenfilename
from gtts import gTTS
from PyPDF2 import PdfReader
import os

book_path = "book.pdf"
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

book = askopenfilename()
reader = PdfReader(book)
text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"

print("Audio Conversion Starting")
tts = gTTS(text)
output_file = os.path.join(output_dir, "audiobook.mp3")
print("Saving Audio To Target Directory")
tts.save(output_file)

print(f"✅ Audiobook saved as {output_file}")