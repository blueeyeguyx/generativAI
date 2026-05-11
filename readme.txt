A projektben egy AI chatbot van implementálva. A chatbot arra van kiélezve, hogy tanítson, de egyéb feladatokat is ellát.

A chatbot futtatásához a következő dolgok kellenek:
- Anaconda
- Csomagok (requirements.txt)
- Groq API kulcs


A chatbot futtatásának lépései:
1. Töltsük le az Anaconda-t a https://www.anaconda.com/download oldalról és telepítsük fel.
- Ajálott lépések a telepítéskor: "Add Anaconda to my PATH environment variable" ne legyen bepipálva, a "Register Anaconda as my default Python" jó ha be van.

2. Miután Anaconda működik, navigáljunk a projekt mappájába: cd <útvonal a jelenlegi pwd-ből>

3. Amint a projekt mappájában vagyunk, az Anaconda promptban futtassuk a következő parancsot:
conda create --name genai python=3.10
Ez létre fog hozni egy környezetet, ahová majd a csomagok telepítődhetnek.

4. Aktiváljuk Anaconda promptban a létrehozott környzetet a következő paranccsal:
conda activate genai 
Fontos, hogy ha más nevet adtunk meg a környezetnek, akkor a "genai" helyett azt a nevet adjuk meg.
Ha ez megvan, akkor a pwd előtt ezt kell látnunk: (genai)

5. Telepítsük a környezetbe a használt csomagokat, és várjuk meg amíg mind telepítve lesz. 
A csomagok a requirements.txt-ben vannak, szóval Anaconda promptban ezzel a paranccsal tudjuk is telepíteni őket:
pip install -r requirements.txt

6. Hozzunk létre egy .env fájlt a projekt mappájában. 
Nyissunk egy böngészőt, és navigáljunk a https://console.groq.com/home oldalra, ahol bejelentkezés után generáljunk egy API kulcsot.
A projekt könyvtárában lévő .env fájlba írjuk bele, hogy "GROQ_API_KEY=".
Ez létrehozza a GROQ_API_KEY nevű környezeti változót. Ennek a változónak értékként adjuk meg (másoljuk be a generált kulcsot az "=" karakter után)

7. Amint mindezzel megvagyunk, az Anaconda Promptban futtassuk a következő parancsot:
python chatbot.py
Ez a parancs fogja elindítani a chatbotot, innentől kezdve beszélgethetünk vele.

Használt technológiák:
- Python
- LangChain
- Groq API
- dotenv
- Conversational Memory
- Prompt Engineering