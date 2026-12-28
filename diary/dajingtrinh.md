# Da Jing's Diary

## 4 dec 2026

Första möte med gruppen, skapade repo:n och planerade framtida möten. Vi kollade också snabbt phase 1 genom att spela spelet och få specifikt 63 poäng i den övre delen av scoreboard:n.

## 9 dec 2026

Bli klar med första fasen. Målet för idag är att bli klar med fas 1-3.

## 10 dec 2026

Diskuterade om att dela upp testena för att lära känna koden bättre.

Mitt mål är att testa att få bonuset när man får 63 eller mer, spelets slut och när vi håller tärningarna.

## 15 dec 2026

Hittade ett spelfel när jag testade köra screen.final == "74" i test_endscreen.py-filen. Den antar att 1, 1, 1, 1, 1 har två par, men de är inte olika par och därmed ska resultaten bli 0. Programmet ger ändå poäng då den anses att vara två par oavsett om det är SAMMA eller OLIKA typer av par.

Hittade också att v betyder verdict när jag testade screen.verdict.
