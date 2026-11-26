import os

api_key = os.getenv("API_KEY")

if api_key:
    print("Status: klucz API zostal wczytany poprawnie (dlugosc:", len(api_key), "znakow).")
else:
    print("Status: brak klucza API w zmiennych srodowiskowych.")

