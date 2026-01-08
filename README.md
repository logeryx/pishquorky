# Zápočtový program Pishquorky

Jako zápočtový program jsem si vybral implementaci hry piškvorky a algoritmu, který umí tuto hru hrát.

## Specifikace

Program Pishquorky je jako klasická hra piškvorky se třemi hernímy módy:

* lokálně, člověk proti člověku - střídavě pokládáte symboly, program označí vítěznou řadu (5 a více stejných za sebou)
* člověk proti počítači - algoritmus vybírá soupeřovy tahy a snaží se vás porazit.
* simulace hry počítače s počítačem - vyberete první symbol a algoritmus hraje sám sproti sobě až dokud jedna strana nevyhraje.

Pro všechna okna se využívá prostředí python balíčku Tkinter.

## Instalace a spuštění

Program se spustí příkazem: `python pishquorky.py`,
nebo spuštěním souboru `LAUNCH.bat`

*Pozn.: Program byl testován a odladěn pouze pro OS Windows.*

## Dokumentace

* [Uživatelská dokumentace](docs/user.md)
* [Programátorská dokumentace](docs/programmer.md)
