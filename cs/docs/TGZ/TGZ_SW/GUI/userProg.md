V programu TGZ GUI je možné spustit testovací uživatelský program. Jeho tvorba je možná například v prostředí `Visual Studio` či `Code::Blocks`.

---

## Popis spuštění uživatelského programu

Připojte se pomocí TGZ GUI II k zařízení TGZ, do kterého chcete nahrát PLC.

V horní části programu v záložkách zvolte záložku `Uživatelský program`.

![TGZ GUI – nahrání firmwaru, krok 1](img/GUI_UPL_01.webp){: style="width:100%;" }

V dolní části programu zvolte záložku `Ovládání`.

![TGZ GUI – nahrání firmwaru, krok 2](img/GUI_UPL_02.webp){: style="width:100%;" }

Pod touto záložkou v poli `Soubor s programem`

![TGZ GUI – nahrání firmwaru, krok 3](img/GUI_UPL_03.webp){: style="width:100%;" }

stiskněte na konci řádku tlačítko `…`.

![TGZ GUI – nahrání firmwaru, krok 4](img/GUI_UPL_04.webp){: style="width:100%;" }

Vyberte požadované PLC a volbu potvrďte. Nyní se v poli `Soubor s programem`

![TGZ GUI – nahrání firmwaru, krok 5](img/GUI_UPL_05.webp){: style="width:100%;" }

objeví cesta k vybranému PLC.

Stiskněte tlačítko `Nahrátí`.

![TGZ GUI – nahrání firmwaru, krok 6](img/GUI_UPL_06.webp){: style="width:100%;" }

Nyní se objeví zpráva nahraného PLC.

![TGZ GUI – nahrání firmwaru, krok 7](img/GUI_UPL_07.webp){: style="width:100%;" }

Pokud vše proběhlo v pořádku a nedošlo k žádnému problému, text v pravém dolním rohu v části `Ovládání`

![TGZ GUI – nahrání firmwaru, krok 8](img/GUI_UPL_08.webp){: style="width:100%;" }

se změní z `Program není načten` na `Program spuštěn` a tlačítka, včetně pozadí textu, změní barvy.

Nyní stiskem tlačítka `Uložení do paměti`

![TGZ GUI – nahrání firmwaru, krok 9](img/GUI_UPL_09.webp){: style="width:100%;" }

uložíte PLC do flash paměti zařízení.

---

## Nastavení parametrů

V horní části TGZ GUI zvolte záložku `Parametry`.

![TGZ GUI – nahrání firmwaru, krok 10](img/GUI_UPL_10.webp){: style="width:100%;" }

V rozbalovací nabídce parametru `CO-UserProgStart`

![TGZ GUI – nahrání firmwaru, krok 11](img/GUI_UPL_11.webp){: style="width:100%;" }

vyberte možnost `1: Yes – from flash`

![TGZ GUI – nahrání firmwaru, krok 12](img/GUI_UPL_12.webp){: style="width:100%;" }

, pokud chcete, aby se PLC automaticky spustilo při startu zařízení.