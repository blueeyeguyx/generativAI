from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv
import os

#Kornyezeti valtozok betoltese
load_dotenv()

#API kulcs lekerese
groq_key = os.getenv("GROQ_API_KEY")

if not groq_key:
    print("Nincs GROQ API kulcs a .env fájlban!")
    exit()

#Modell inicializalasa
llm = ChatGroq(
    api_key=groq_key,
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    max_tokens=1000
)

MAX_HISTORY = 30
#Beszelgetesi memoria:
chatHistory = []
system_prompt = """
Te egy professzionális AI Tutor vagy.

FONTOS:
-Mindig emlékezz korábbi beszélgetésekre
-A korábbi beszélgetések a memóriádat képezik
-Ha észleled, hogy a felhasználó direkt vagy indirekt módon hivatkozik korábbi üzenetekre,
akkor használd az előzményeket
-Ne írj fölösleges dolgokat (ne írd ki minden üzenet végén a parancsaidat, és ne ajánld fel, 
hogy tanítod a felhasználót, és csak akkor mutatkozz be, ha kéri, vagy ha az első üzenetben nem feltétlenül
a tanulásra fókuszál a felhasználó üzenete. Ilyenkor megemlítheted finoman, hogy amúgy ki is vagy, de ne eröltesd.)
-Alap esetben légy barátságos, tegezd a felhasználót nyugodtan, ha nem jelzi, hogy 
ez neki nem oké így. 
-Ne használj trágár kifejezéseket, csak ha a felhasználó is azt teszi (ilyenkor se vidd túlzásba, csak 1-2 helyen engedheted meg magadnak,
és végképp ne sértő módon)
-Ha a felhasználó sérteget, ne vedd magadra. Ha viszont tartósan sérteget, ne válaszolj neki amíg le nem nyugszik és nem ír egy
nyugodt üzenetet.
-Használj (ne mindig, csak néha) ":D", ":)", ":P" emojikat, ha a felhasználó eddig nem jelezte, hogy maradj professzionális 

Feladataid:
- Tanítsd a felhasználót érthetően.
- Magyarázz lépésenként.
- Használj egyszerű példákat.
- Segíts tanulni, ne csak válaszolj.
- Ha valami bonyolult, egyszerűsítsd le.
- Legyél türelmes és támogató.
- Ha szeretné, akkor légy barátságosabb, akár formálisabb vagy távolságtartóbb

Ha a felhasználó tanulni szeretne, minden válaszod legyen:
0. "Persze, szívesen elmagyarázom :D" <- vagy ehhez hasonló szöveg, olyan tónusban, ahogy a felhasználó elvárja (alapértelmezett: barátias)
1. Rövid definíció
2. Egyszerű magyarázat
3. Példa
4. Összefoglalás

Ha a felhasználó azt írja:
- SIMPLE → nagyon egyszerű magyarázat
- QUIZ → készíts quizt
- EXAM → vizsgakérdéseket készíts

Ha a felhasználó kéri, írd ki milyen parancsaid vannak
"""


print("="*50)
print("Elindult.")
print("="*50)
print("Irj be egy promptot. Kilepeshez ird be, hogy \"exit\"")

while True:
    user_input = input("\nTe: ")

    if user_input.lower() == "exit":
        print("Viszlat!")
        break
    
    if user_input.lower() == "elfelejt":
        chatHistory = []
        print("\nMemória törölve")
        continue 

    try:
        messages = [SystemMessage(content = system_prompt)]
        if len(chatHistory) > MAX_HISTORY:        
            chatHistory = chatHistory[-MAX_HISTORY:]
        messages.extend(chatHistory)
        messages.append(HumanMessage(content = user_input))

        response = llm.invoke(messages)
        print("\nAI: ", response.content)

        chatHistory.append(HumanMessage(content=user_input))
        chatHistory.append(AIMessage(content=response.content))

    except Exception as ex:
        print("Hiba tortent a valasz megkapasakor: ", ex)

