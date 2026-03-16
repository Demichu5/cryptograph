# Crypto Experiments

algorytm szyfrowania symetrycznego wykorzystującym zmienną entropię czasu.

##  Dynamic Key Encryption (Time-based OTP)
Najciekawszym elementem projektu jest algorytm szyfrowania, który rozwiązuje problem statycznych kluczy poprzez **dynamiczną generację klucza (Dynamic Key Generation)**.

* **Mechanizm:** Klucz jest generowany w czasie rzeczywistym na podstawie aktualnych parametrów systemowych: dnia, miesiąca oraz godziny.
* **Zmienna Entropia:** Ta sama wiadomość zaszyfrowana o 13:59 i 14:01 wygeneruje zupełnie inny wynik (Hash/Ciphertext), co utrudnia analizę statystyczną.
* **Logika Odwracalna:** Implementacja funkcji `hash` oraz `unHash` zapewnia matematyczną spójność i możliwość pełnego odzyskania danych przy zachowaniu synchronizacji czasu.
