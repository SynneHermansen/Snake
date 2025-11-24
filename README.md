🐍 Snake Game

Dette er hovedlogikken for en implementasjon av det klassiske Snake-spillet, utviklet som en del av INF100-kurset. 
Spillet er bygget rundt en grid-struktur og bruker event-basert programmering for å håndtere bevegelse, tilstander og brukerinput.

**Spillmekanikk og Funksjoner**

Brettstørrelse: 7x9 rutenett (definnes av app.board i app_started).

Slange: Representert av positive heltall i app.board, der hodet har høyest tall (størrelsen).

Mat/Eple: Representert av verdien -1.

Tilstander: start, active, pause, gameover, winner.

Highscore: Spillet holder oversikt over highscore lokalt under én kjøring.

**Hvordan Spille**
Spillet styres utelukkende via tastaturet:

Enter: Starter spillet fra start-skjermen.

Piltaster: Styrer slangens retning (Nord, Sør, Vest, Øst).

P: Setter spillet på pause (pause) og fortsetter fra pause.

S : Starter spillet helt på nytt fra pause-tilstand.

R: Restarter spillet fra gameover-skjermen.

1-4: Velg vanskelighetsgrad/hastighet i start-skjermen.
