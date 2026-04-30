import pyttsx3
import PyPDF2
from tkinter.filedialog import askopenfilename

# 1. Select the PDF file
book = askopenfilename()

if book:
    # 2. Initialize the PDF reader
    pdfReader = PyPDF2.PdfReader(book)

    # 3. Get the total number of pages
    pages = len(pdfReader.pages)

    # 4. Initialize and Configure the Text-to-Speech engine
    player = pyttsx3.init()

    # --- VOICE CUSTOMIZATION ---
    # Get available voices
    voices = player.getProperty('voices')
    
    # Change voice: [0] is usually male, [1] is usually female
    # Most users find the female voice (Index 1) clearer on Windows/Mac
    player.setProperty('voice', voices[1].id)

    # Adjust Speed: Default is 200. Lowering it to 150 makes it much clearer.
    player.setProperty('rate', 150)

    # Adjust Volume: Range 0.0 to 1.0
    player.setProperty('volume', 1.0)
    # ---------------------------

    # 5. Loop through each page
    for num in range(0, pages):
        page = pdfReader.pages[num]
        text = page.extract_text()
        
        if text:
            print(f"Reading page {num + 1}...")
            player.say(text)
            player.runAndWait()
else:
    print("No file selected.")