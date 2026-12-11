##Záložka **Parameters**

V záložce **Parameters** je dostupné nastavení veškerých parametrů servozesilovače TGZ.
Kromě tohoto podrobného nastavení je zde možné najít i detailní informace o připojeném servozesilovači (typ, výrobní číslo, atd.).

![TGZ GUI – parametry servozesilovače](img/GUIparams.png){: style="width:100%;" }

Otevřené okno se dále skládá z několika podoken:

- BASIC GROUPS - seznam skupin parametrů (v jednotlivých skupinách je možné nalézt a nastavit veškeré parametry servozesilovače).
- USER GROUPS - uživatelské skupiny (umožňují nastavení zobrazování vybraných skupin parametrů).
- DRIVE INFO - zobrazí informace o daném servozesilovači (typ, sériové číslo, verze HW, verze firmware, atd.).
- PARAMETERS - zobrazení a editování parametrů aktivní skupiny.
- MONITORED VALUES - AXIS 1 - zobrazuje základní informace o stavu (poloha, rychlost, proud atd.) osy 1 servozesilovače TGZ, zobrazí kód případné chyby a umožňuje její reset.
- MONITORED VALUES - AXIS 2 - zobrazuje základní informace o stavu (poloha, rychlost, proud atd.) osy 2 servozesilovače TGZ, zobrazí kód případné chyby a umožňuje její reset.

V dolní části okna se pak nachází informativní stavový řádek s několika funkčními tlačítky:

<div class="grid cards" markdown>

-   **COMMON**

    ---
	![Ikona Společné](../../../common/img/icoCommon.png){: style="width:50%;" }

-	informace o stavu HW ENABLE

-   **AXIS 1**

    ---
	![Ikona Osa 1](../../../common/img/icoAx1.png){: style="width:85%;" }

-	- zobrazení informací o stavu osy 1 (chyba, varovné hlášení SW Enable)
    - funkční tlačítko Enable umožňuje zapnutí SW ENABLE u osy 1
    - funkční tlačítko Disable umožňuje vypnutí SW ENABLE u osy 1
	
-   **AXIS 2**

    ---
	![Ikona Osa 2](../../../common/img/icoAx2.png){: style="width:85%;" }

-	- zobrazení informací o stavu osy 2 (chyba, varovné hlášení SW Enable)
    - funkční tlačítko Enable umožňuje zapnutí SW ENABLE u osy 2
    - funkční tlačítko Disable umožňuje vypnutí SW ENABLE u osy 2
		
</div>

##Základní parametry TGZ v TGZ GUI {#GUIbasicParams}
<table>
	<tr>
		<td bgcolor="#92D04F">Name</td>
		<td bgcolor="#92D04F">Axis</td>
		<td bgcolor="#92D04F">Basic Group</td>
		<td bgcolor="#92D04F">Index (ETH)</td>
		<td bgcolor="#92D04F">Group<br>Index</td>
		<td bgcolor="#92D04F">Item<br>Index</td>
		<td bgcolor="#92D04F">Access</td>
		<td bgcolor="#92D04F">Unit</td>
		<td bgcolor="#92D04F">Size</td>
		<td bgcolor="#92D04F">Popis [CZ]</td>
	</tr>
	<tr>
		<td>C-Type1</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x2000</td>
		<td>0</td>
		<td>0</td>
		<td>read-only</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Typové označení servozesilovače 1/5</td>
	</tr>
	<tr>
		<td>C-Type2</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x2001</td>
		<td>0</td>
		<td>1</td>
		<td>read-only</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Typové označení servozesilovače 2/5</td>
	</tr>
	<tr>
		<td>C-Type3</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x2002</td>
		<td>0</td>
		<td>2</td>
		<td>read-only</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Typové označení servozesilovače 3/5</td>
	</tr>
	<tr>
		<td>C-Type4</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x2003</td>
		<td>0</td>
		<td>3</td>
		<td>read-only</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Typové označení servozesilovače 4/5</td>
	</tr>
	<tr>
		<td>C-Type5</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x2004</td>
		<td>0</td>
		<td>4</td>
		<td>read-only</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Typové označení servozesilovače 5/5</td>
	</tr>
	<tr>
		<td>C-HWVer</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x2005</td>
		<td>0</td>
		<td>5</td>
		<td>read-only</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Verze HW</td>
	</tr>
	<tr>
		<td>C-FWVer</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x2006</td>
		<td>0</td>
		<td>6</td>
		<td>read-only</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Verze firmware</td>
	</tr>
	<tr>
		<td>C-FWBuild1</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x2007</td>
		<td>0</td>
		<td>7</td>
		<td>read-only</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Datum a cas vytvoreni firmware 1/5</td>
	</tr>
	<tr>
		<td>C-FWBuild2</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x2008</td>
		<td>0</td>
		<td>8</td>
		<td>read-only</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Datum a cas vytvoreni firmware 2/5</td>
	</tr>
	<tr>
		<td>C-FWBuild3</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x2009</td>
		<td>0</td>
		<td>9</td>
		<td>read-only</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Datum a cas vytvoreni firmware 3/5</td>
	</tr>
	<tr>
		<td>C-FWBuild4</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x200A</td>
		<td>0</td>
		<td>10</td>
		<td>read-only</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Datum a cas vytvoreni firmware 4/5</td>
	</tr>
	<tr>
		<td>C-FWBuild5</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x200B</td>
		<td>0</td>
		<td>11</td>
		<td>read-only</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Datum a cas vytvoreni firmware 5/5</td>
	</tr>
	<tr>
		<td>C-IPAddress</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x200C</td>
		<td>0</td>
		<td>12</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>IP adresa servisního UDP kanálu X11</td>
	</tr>
	<tr>
		<td>C-ID</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x200D</td>
		<td>0</td>
		<td>13</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>ID pro využití na sběrnici</td>
	</tr>
	<tr>
		<td>C-SyncTime</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x200E</td>
		<td>0</td>
		<td>14</td>
		<td>read-only</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Měřený čas mezi synchronizačními pulsy na<br>sběrnicei (pokud je využito DC)</td>
	</tr>
	<tr>
		<td>C-Enable_1G</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x200F</td>
		<td>0</td>
		<td>15</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Povolení rychlosti sběrnice 1G (v přípravě)</td>
	</tr>
	<tr>
		<td>C-SetCycleTime</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x2010</td>
		<td>0</td>
		<td>16</td>
		<td>read-write</td>
		<td>us</td>
		<td>32 bits</td>
		<td>Očekáváná komunikační perioda na sběrnici<br>(pokud není využito DC)</td>
	</tr>
	<tr>
		<td>C-UserProgStart</td>
		<td></td>
		<td bgcolor="#FFFF00">Common</td>
		<td>0x2011</td>
		<td>0</td>
		<td>17</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Povolení automatického startu uživatelského programu : 0 .. Nespouští se, 1 .. Spouští se z interní flash,(2 .. Spouští se z SD karty .. V<br>přípravě)</td>
	</tr>
	<tr>
		<td>M-Name1</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2100</td>
		<td>1</td>
		<td>0</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název motoru 1 1/6</td>
	</tr>
	<tr>
		<td>M-Name1</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2200</td>
		<td>2</td>
		<td>0</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název motoru 2 1/6</td>
	</tr>
	<tr>
		<td>M-Name2</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2101</td>
		<td>1</td>
		<td>1</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název motoru 1 2/6</td>
	</tr>
	<tr>
		<td>M-Name2</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2201</td>
		<td>2</td>
		<td>1</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název motoru 2 2/6</td>
	</tr>
	<tr>
		<td>M-Name3</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2102</td>
		<td>1</td>
		<td>2</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název motoru 1 3/6</td>
	</tr>
	<tr>
		<td>M-Name3</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2202</td>
		<td>2</td>
		<td>2</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název motoru 2 3/6</td>
	</tr>
	<tr>
		<td>M-Name4</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2103</td>
		<td>1</td>
		<td>3</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název motoru 1 4/6</td>
	</tr>
	<tr>
		<td>M-Name4</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2203</td>
		<td>2</td>
		<td>3</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název motoru 2 4/6</td>
	</tr>
	<tr>
		<td>M-Name5</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2104</td>
		<td>1</td>
		<td>4</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název motoru 1 5/6</td>
	</tr>
	<tr>
		<td>M-Name5</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2204</td>
		<td>2</td>
		<td>4</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název motoru 2 5/6</td>
	</tr>
	<tr>
		<td>M-Name6</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2105</td>
		<td>1</td>
		<td>5</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název motoru 1 6/6</td>
	</tr>
	<tr>
		<td>M-Name6</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2205</td>
		<td>2</td>
		<td>5</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název motoru 2 6/6</td>
	</tr>
	<tr>
		<td>M-Inull</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2106</td>
		<td>1</td>
		<td>6</td>
		<td>read-write</td>
		<td>mA(rms)</td>
		<td>32 bits</td>
		<td>Povolený trvalý efektivní proud pro motor 1</td>
	</tr>
	<tr>
		<td>M-Inull</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2206</td>
		<td>2</td>
		<td>6</td>
		<td>read-write</td>
		<td>mA(rms)</td>
		<td>32 bits</td>
		<td>Povolený trvalý efektivní proud pro motor 2</td>
	</tr>
	<tr>
		<td>M-Ipeak</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2107</td>
		<td>1</td>
		<td>7</td>
		<td>read-write</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Povolená špičková hodnota amplitudy proudu<br>pro motor 1 (Iamp = 1.41 * Irms)</td>
	</tr>
	<tr>
		<td>M-Ipeak</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2207</td>
		<td>2</td>
		<td>7</td>
		<td>read-write</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Povolená špičková hodnota amplitudy proudu<br>pro motor 2 (Iamp = 1.41 * Irms)</td>
	</tr>
	<tr>
		<td>M-Nmax</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2108</td>
		<td>1</td>
		<td>8</td>
		<td>read-write</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Maximální povolená rychlost motoru 1</td>
	</tr>
	<tr>
		<td>M-Nmax</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2208</td>
		<td>2</td>
		<td>8</td>
		<td>read-write</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Maximální povolená rychlost motoru 2</td>
	</tr>
	<tr>
		<td>M-Polepairs</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2109</td>
		<td>1</td>
		<td>9</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Počet pólpárů motoru 1 ( pólpáry = póly / 2)</td>
	</tr>
	<tr>
		<td>M-Polepairs</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x2209</td>
		<td>2</td>
		<td>9</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Počet pólpárů motoru 2 ( pólpáry = póly / 2)</td>
	</tr>
	<tr>
		<td>M-CommutOffset</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x210A</td>
		<td>1</td>
		<td>10</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Úhlové posunutí nuly snímače vůči statorovému<br>vinutí motoru 1</td>
	</tr>
	<tr>
		<td>M-CommutOffset</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x220A</td>
		<td>2</td>
		<td>10</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Úhlové posunutí nuly snímače vůči statorovému<br>vinutí motoru 2</td>
	</tr>
	<tr>
		<td>M-MinResTerm</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x210B</td>
		<td>1</td>
		<td>11</td>
		<td>read-write</td>
		<td>Ohm</td>
		<td>32 bits</td>
		<td>Minimální odpor teplotního snímače motoru 1 pro vyhodnocení poruchy - vysoká teplota (pouze pro digitální snímače polohy s připojeným teplotním čidlem)</td>
	</tr>
	<tr>
		<td>M-MinResTerm</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x220B</td>
		<td>2</td>
		<td>11</td>
		<td>read-write</td>
		<td>Ohm</td>
		<td>32 bits</td>
		<td>Minimální odpor teplotního snímače motoru 2 pro vyhodnocení poruchy - vysoká teplota (pouze pro digitální snímače polohy s připojeným teplotním čidlem)</td>
	</tr>
	<tr>
		<td>M-MaxResTerm</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x210C</td>
		<td>1</td>
		<td>12</td>
		<td>read-write</td>
		<td>Ohm</td>
		<td>32 bits</td>
		<td>Maximální odpor teplotního snímače motoru 1 pro vyhodnocení poruchy - vysoká teplota (pouze pro digitální snímače polohy s připojeným teplotním čidlem)</td>
	</tr>
	<tr>
		<td>M-MaxResTerm</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x220C</td>
		<td>2</td>
		<td>12</td>
		<td>read-write</td>
		<td>Ohm</td>
		<td>32 bits</td>
		<td>Maximální odpor teplotního snímače motoru 2 pro vyhodnocení poruchy - vysoká teplota (pouze pro digitální snímače polohy s připojeným teplotním čidlem)</td>
	</tr>
	<tr>
		<td>M-StaticBrake</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x210D</td>
		<td>1</td>
		<td>13</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Statická brzda motoru 1 : 1 = ano, 0 = ne</td>
	</tr>
	<tr>
		<td>M-StaticBrake</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x220D</td>
		<td>2</td>
		<td>13</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Statická brzda motoru 2 : 1 = ano, 0 = ne</td>
	</tr>
	<tr>
		<td>M-ThermTimeConst</td>
		<td>Axis 1</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x210E</td>
		<td>1</td>
		<td>14</td>
		<td>read-write</td>
		<td>s</td>
		<td>32 bits</td>
		<td>Teplotní časová konstanta motoru 1</td>
	</tr>
	<tr>
		<td>M-ThermTimeConst</td>
		<td>Axis 2</td>
		<td bgcolor="#FFC000">Motor</td>
		<td>0x220E</td>
		<td>2</td>
		<td>14</td>
		<td>read-write</td>
		<td>s</td>
		<td>32 bits</td>
		<td>Teplotní časová konstanta motoru 2</td>
	</tr>
	<tr>
		<td>D-Name1</td>
		<td>Axis 1</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x2300</td>
		<td>3</td>
		<td>0</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název pohonu 1 1/3</td>
	</tr>
	<tr>
		<td>D-Name1</td>
		<td>Axis 2</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x2400</td>
		<td>4</td>
		<td>0</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název pohonu 2 1/3</td>
	</tr>
	<tr>
		<td>D-Name2</td>
		<td>Axis 1</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x2301</td>
		<td>3</td>
		<td>1</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název pohonu 1 2/3</td>
	</tr>
	<tr>
		<td>D-Name2</td>
		<td>Axis 2</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x2401</td>
		<td>4</td>
		<td>1</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název pohonu 2 2/3</td>
	</tr>
	<tr>
		<td>D-Name3</td>
		<td>Axis 1</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x2302</td>
		<td>3</td>
		<td>2</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název pohonu 1 3/3</td>
	</tr>
	<tr>
		<td>D-Name3</td>
		<td>Axis 2</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x2402</td>
		<td>4</td>
		<td>2</td>
		<td>read-write</td>
		<td>chars</td>
		<td>32 bits</td>
		<td>Název pohonu 2 3/3</td>
	</tr>
	<tr>
		<td>D-Mode</td>
		<td>Axis 1</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x2303</td>
		<td>3</td>
		<td>3</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Režim pohonu 1 - popis v manuálu</td>
	</tr>
	<tr>
		<td>D-Mode</td>
		<td>Axis 2</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x2403</td>
		<td>4</td>
		<td>3</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Režim pohonu 2 - popis v manuálu</td>
	</tr>
	<tr>
		<td>D-DelayEnable_Hwen</td>
		<td>Axis 1</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x230A</td>
		<td>3</td>
		<td>10</td>
		<td>read-write</td>
		<td>0.1ms</td>
		<td>32 bits</td>
		<td>Zpoždění enable pohonu 1 po nastupné hraně<br>signálu hw enable X1</td>
	</tr>
	<tr>
		<td>D-DelayEnable_Hwen</td>
		<td>Axis 2</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x240A</td>
		<td>4</td>
		<td>10</td>
		<td>read-write</td>
		<td>0.1ms</td>
		<td>32 bits</td>
		<td>Zpoždění enable pohonu 2 po nastupné hraně<br>signálu hw enable X1</td>
	</tr>
	<tr>
		<td>D-DelayUnbrake_Enable</td>
		<td>Axis 1</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x230B</td>
		<td>3</td>
		<td>11</td>
		<td>read-write</td>
		<td>0.1ms</td>
		<td>32 bits</td>
		<td>Zpoždění uvolnění brzdy motoru 1 po enable<br>pohonu</td>
	</tr>
	<tr>
		<td>D-DelayUnbrake_Enable</td>
		<td>Axis 2</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x240B</td>
		<td>4</td>
		<td>11</td>
		<td>read-write</td>
		<td>0.1ms</td>
		<td>32 bits</td>
		<td>Zpoždění uvolnění brzdy motoru 2 po enable<br>pohonu</td>
	</tr>
	<tr>
		<td>D-DelayDisable_Brake</td>
		<td>Axis 1</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x230C</td>
		<td>3</td>
		<td>12</td>
		<td>read-write</td>
		<td>0.1ms</td>
		<td>32 bits</td>
		<td>Zpoždění disble pohonu 1 po zabrždění motoru</td>
	</tr>
	<tr>
		<td>D-DelayDisable_Brake</td>
		<td>Axis 2</td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x240C</td>
		<td>4</td>
		<td>12</td>
		<td>read-write</td>
		<td>0.1ms</td>
		<td>32 bits</td>
		<td>Zpoždění disble pohonu 2 po zabrždění motoru</td>
	</tr>
	<tr>
		<td>D-VoltDCLinkMinErrLim</td>
		<td></td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x230D</td>
		<td>3</td>
		<td>13</td>
		<td>read-write</td>
		<td>V</td>
		<td>32 bits</td>
		<td>Minimální napětí meziobvodu pro vyhodnocení<br>chyby podpětí</td>
	</tr>
	<tr>
		<td>D-VoltDCLinkMaxErrLim</td>
		<td></td>
		<td bgcolor="#FF7474">Drive</td>
		<td>0x230E</td>
		<td>3</td>
		<td>14</td>
		<td>read-write</td>
		<td>V</td>
		<td>32 bits</td>
		<td>Maximální napětí meziobvodu pro vyhodnocení<br>chyby přepětí</td>
	</tr>
	<tr>
		<td>C-K</td>
		<td>Axis 1</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2500</td>
		<td>5</td>
		<td>0</td>
		<td>read-write</td>
		<td>mV/A</td>
		<td>32 bits</td>
		<td>Zesílení proudového regulátoru složky Q</td>
	</tr>
	<tr>
		<td>C-K</td>
		<td>Axis 2</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2600</td>
		<td>6</td>
		<td>0</td>
		<td>read-write</td>
		<td>mV/A</td>
		<td>32 bits</td>
		<td>Zesílení proudového regulátoru složky Q</td>
	</tr>
	<tr>
		<td>C-Ti</td>
		<td>Axis 1</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2501</td>
		<td>5</td>
		<td>1</td>
		<td>read-write</td>
		<td>µs</td>
		<td>32 bits</td>
		<td>Integrační čas proudového regulátoru</td>
	</tr>
	<tr>
		<td>C-Ti</td>
		<td>Axis 2</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2601</td>
		<td>6</td>
		<td>1</td>
		<td>read-write</td>
		<td>µs</td>
		<td>32 bits</td>
		<td>Integrační čas proudového regulátoru</td>
	</tr>
	<tr>
		<td>C-KDr</td>
		<td>Axis 1</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2502</td>
		<td>5</td>
		<td>2</td>
		<td>read-write</td>
		<td>%</td>
		<td>32 bits</td>
		<td>Zesílení proudového regulátoru složky D<br>relativně k zesílení složky Q K</td>
	</tr>
	<tr>
		<td>C-KDr</td>
		<td>Axis 2</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2602</td>
		<td>6</td>
		<td>2</td>
		<td>read-write</td>
		<td>%</td>
		<td>32 bits</td>
		<td>Zesílení proudového regulátoru složky D<br>relativně k zesílení složky Q K</td>
	</tr>
	<tr>
		<td>C-Tc</td>
		<td>Axis 1</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2503</td>
		<td>5</td>
		<td>3</td>
		<td>read-write</td>
		<td>µs</td>
		<td>32 bits</td>
		<td>Časová konstanta filtru žádaného proudu<br>(nevyužito)</td>
	</tr>
	<tr>
		<td>C-Tc</td>
		<td>Axis 2</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2603</td>
		<td>6</td>
		<td>3</td>
		<td>read-write</td>
		<td>µs</td>
		<td>32 bits</td>
		<td>Časová konstanta filtru žádaného proudu<br>(nevyužito)</td>
	</tr>
	<tr>
		<td>C-Filt</td>
		<td>Axis 1</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2504</td>
		<td>5</td>
		<td>4</td>
		<td>read-write</td>
		<td>%</td>
		<td>32 bits</td>
		<td>Procentuální hodnota filtrované části žádaného proudu (100 = 100% filtrováno) (nevyužito)</td>
	</tr>
	<tr>
		<td>C-Filt</td>
		<td>Axis 2</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2604</td>
		<td>6</td>
		<td>4</td>
		<td>read-write</td>
		<td>%</td>
		<td>32 bits</td>
		<td>Procentuální hodnota filtrované části žádaného proudu (100 = 100% filtrováno) (nevyužito)</td>
	</tr>
	<tr>
		<td>C-LimN</td>
		<td>Axis 1</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2505</td>
		<td>5</td>
		<td>5</td>
		<td>read-write</td>
		<td>0,1%</td>
		<td>32 bits</td>
		<td>Omezení záporné amplitudy proudu (na výstupu rychlostního regulátoru) relativně k M-Inull</td>
	</tr>
	<tr>
		<td>C-LimN</td>
		<td>Axis 2</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2605</td>
		<td>6</td>
		<td>5</td>
		<td>read-write</td>
		<td>0,1%</td>
		<td>32 bits</td>
		<td>Omezení záporné amplitudy proudu (na výstupu rychlostního regulátoru) relativně k M-Inull</td>
	</tr>
	<tr>
		<td>C-LimP</td>
		<td>Axis 1</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2506</td>
		<td>5</td>
		<td>6</td>
		<td>read-write</td>
		<td>0,1%</td>
		<td>32 bits</td>
		<td>Omezení kladné amplitudy proudu (na výstupu rychlostního regulátoru) relativně k M-Inull</td>
	</tr>
	<tr>
		<td>C-LimP</td>
		<td>Axis 2</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2606</td>
		<td>6</td>
		<td>6</td>
		<td>read-write</td>
		<td>0,1%</td>
		<td>32 bits</td>
		<td>Omezení kladné amplitudy proudu (na výstupu rychlostního regulátoru) relativně k M-Inull</td>
	</tr>
	<tr>
		<td>C-VoltLimMin</td>
		<td>Axis 1</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2507</td>
		<td>5</td>
		<td>7</td>
		<td>read-write</td>
		<td>%</td>
		<td>32 bits</td>
		<td>Omezení záporného napětí na výstupu<br>proudového regulátoru</td>
	</tr>
	<tr>
		<td>C-VoltLimMin</td>
		<td>Axis 2</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2607</td>
		<td>6</td>
		<td>7</td>
		<td>read-write</td>
		<td>%</td>
		<td>32 bits</td>
		<td>Omezení záporného napětí na výstupu<br>proudového regulátoru</td>
	</tr>
	<tr>
		<td>C-VoltLimMax</td>
		<td>Axis 1</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2508</td>
		<td>5</td>
		<td>8</td>
		<td>read-write</td>
		<td>%</td>
		<td>32 bits</td>
		<td>Omezení kladného napětí na výstupu<br>proudového regulátoru</td>
	</tr>
	<tr>
		<td>C-VoltLimMax</td>
		<td>Axis 2</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2608</td>
		<td>6</td>
		<td>8</td>
		<td>read-write</td>
		<td>%</td>
		<td>32 bits</td>
		<td>Omezení kladného napětí na výstupu<br>proudového regulátoru</td>
	</tr>
	<tr>
		<td>C-CogCompFac</td>
		<td>Axis 1</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2509</td>
		<td>5</td>
		<td>9</td>
		<td>read-write</td>
		<td>%</td>
		<td>32 bits</td>
		<td>Faktor kompenzace coggingu 0.. Vypnuto<br>(před zapnutím musí být změřena kompenzační tabulka pro daný motor)</td>
	</tr>
	<tr>
		<td>C-CogCompFac</td>
		<td>Axis 2</td>
		<td bgcolor="#C198E0">Currentcontroller</td>
		<td>0x2609</td>
		<td>6</td>
		<td>9</td>
		<td>read-write</td>
		<td>%</td>
		<td>32 bits</td>
		<td>Faktor kompenzace coggingu 0.. Vypnuto (před zapnutím musí být změřena kompenzační<br>tabulka pro daný motor)</td>
	</tr>
	<tr>
		<td>V-K</td>
		<td>Axis 1</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2700</td>
		<td>7</td>
		<td>0</td>
		<td>read-write</td>
		<td>mA/1000rpm</td>
		<td>32 bits</td>
		<td>Zesílení rychlostního regulátoru</td>
	</tr>
	<tr>
		<td>V-K</td>
		<td>Axis 2</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2800</td>
		<td>8</td>
		<td>0</td>
		<td>read-write</td>
		<td>mA/1000rpm</td>
		<td>32 bits</td>
		<td>Zesílení rychlostního regulátoru</td>
	</tr>
	<tr>
		<td>V-Ti</td>
		<td>Axis 1</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2701</td>
		<td>7</td>
		<td>1</td>
		<td>read-write</td>
		<td>µs</td>
		<td>32 bits</td>
		<td>Integrační čas rychlostního regulátoru</td>
	</tr>
	<tr>
		<td>V-Ti</td>
		<td>Axis 2</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2801</td>
		<td>8</td>
		<td>1</td>
		<td>read-write</td>
		<td>µs</td>
		<td>32 bits</td>
		<td>Integrační čas rychlostního regulátoru</td>
	</tr>
	<tr>
		<td>V-LimN</td>
		<td>Axis 1</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2702</td>
		<td>7</td>
		<td>2</td>
		<td>read-write</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Omezení maximální záporné rychlosti (na<br>výstupu polohového regulátoru)</td>
	</tr>
	<tr>
		<td>V-LimN</td>
		<td>Axis 2</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2802</td>
		<td>8</td>
		<td>2</td>
		<td>read-write</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Omezení maximální záporné rychlosti (na<br>výstupu polohového regulátoru)</td>
	</tr>
	<tr>
		<td>V-LimP</td>
		<td>Axis 1</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2703</td>
		<td>7</td>
		<td>3</td>
		<td>read-write</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Omezení maximální kladné rychlosti (na výstupu<br>polohového regulátoru)</td>
	</tr>
	<tr>
		<td>V-LimP</td>
		<td>Axis 2</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2803</td>
		<td>8</td>
		<td>3</td>
		<td>read-write</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Omezení maximální kladné rychlosti (na výstupu<br>polohového regulátoru)</td>
	</tr>
	<tr>
		<td>V-Tfb</td>
		<td>Axis 1</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2704</td>
		<td>7</td>
		<td>4</td>
		<td>read-write</td>
		<td>µs</td>
		<td>32 bits</td>
		<td>časová konstanta filtru (dolní propust) skutečné<br>rychlosti (nevyužito)</td>
	</tr>
	<tr>
		<td>V-Tfb</td>
		<td>Axis 2</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2804</td>
		<td>8</td>
		<td>4</td>
		<td>read-write</td>
		<td>µs</td>
		<td>32 bits</td>
		<td>časová konstanta filtru (dolní propust) skutečné<br>rychlosti (nevyužito)</td>
	</tr>
	<tr>
		<td>V-Tv</td>
		<td>Axis 1</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2705</td>
		<td>7</td>
		<td>5</td>
		<td>read-write</td>
		<td>µs</td>
		<td>32 bits</td>
		<td>časová konstanta filtru (dolní propust) žádané<br>rychlosti (nevyužito)</td>
	</tr>
	<tr>
		<td>V-Tv</td>
		<td>Axis 2</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2805</td>
		<td>8</td>
		<td>5</td>
		<td>read-write</td>
		<td>µs</td>
		<td>32 bits</td>
		<td>časová konstanta filtru (dolní propust) žádané<br>rychlosti (nevyužito)</td>
	</tr>
	<tr>
		<td>V-FiFact</td>
		<td>Axis 1</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2706</td>
		<td>7</td>
		<td>6</td>
		<td>read-write</td>
		<td>0,1%</td>
		<td>32 bits</td>
		<td>Faktor filtrace rychlosti 0..nefiltrováno<br>(nevyužito)</td>
	</tr>
	<tr>
		<td>V-FiFact</td>
		<td>Axis 2</td>
		<td bgcolor="#B3DCE7">Velocitycontroller</td>
		<td>0x2806</td>
		<td>8</td>
		<td>6</td>
		<td>read-write</td>
		<td>0,1%</td>
		<td>32 bits</td>
		<td>Faktor filtrace rychlosti 0..nefiltrováno<br>(nevyužito)</td>
	</tr>
	<tr>
		<td>P-K</td>
		<td>Axis 1</td>
		<td bgcolor="#00B0F0">Positioncontroller</td>
		<td>0x2900</td>
		<td>9</td>
		<td>0</td>
		<td>read-write</td>
		<td>0.001 1/s</td>
		<td>32 bits</td>
		<td>Zesílení polohového regulátoru</td>
	</tr>
	<tr>
		<td>P-K</td>
		<td>Axis 2</td>
		<td bgcolor="#00B0F0">Positioncontroller</td>
		<td>0x2A00</td>
		<td>10</td>
		<td>0</td>
		<td>read-write</td>
		<td>0.001 1/s</td>
		<td>32 bits</td>
		<td>Zesílení polohového regulátoru</td>
	</tr>
	<tr>
		<td>P-SFF</td>
		<td>Axis 1</td>
		<td bgcolor="#00B0F0">Positioncontroller</td>
		<td>0x2901</td>
		<td>9</td>
		<td>1</td>
		<td>read-write</td>
		<td>0,1%</td>
		<td>32 bits</td>
		<td>Rychlostní předkorekce</td>
	</tr>
	<tr>
		<td>P-SFF</td>
		<td>Axis 2</td>
		<td bgcolor="#00B0F0">Positioncontroller</td>
		<td>0x2A01</td>
		<td>10</td>
		<td>1</td>
		<td>read-write</td>
		<td>0,1%</td>
		<td>32 bits</td>
		<td>Rychlostní předkorekce</td>
	</tr>
	<tr>
		<td>P-MaxAngleError</td>
		<td>Axis 1</td>
		<td bgcolor="#00B0F0">Positioncontroller</td>
		<td>0x2902</td>
		<td>9</td>
		<td>2</td>
		<td>read-write</td>
		<td>---</td>
		<td>32 bits</td>
		<td>maximální poziční chyba - úhel</td>
	</tr>
	<tr>
		<td>P-MaxAngleError</td>
		<td>Axis 2</td>
		<td bgcolor="#00B0F0">Positioncontroller</td>
		<td>0x2A02</td>
		<td>10</td>
		<td>2</td>
		<td>read-write</td>
		<td>---</td>
		<td>32 bits</td>
		<td>maximální poziční chyba - úhel</td>
	</tr>
	<tr>
		<td>P-MaxRevolError</td>
		<td>Axis 1</td>
		<td bgcolor="#00B0F0">Positioncontroller</td>
		<td>0x2903</td>
		<td>9</td>
		<td>3</td>
		<td>read-write</td>
		<td>---</td>
		<td>32 bits</td>
		<td>maximální poziční chyba - otáčky</td>
	</tr>
	<tr>
		<td>P-MaxRevolError</td>
		<td>Axis 2</td>
		<td bgcolor="#00B0F0">Positioncontroller</td>
		<td>0x2A03</td>
		<td>10</td>
		<td>3</td>
		<td>read-write</td>
		<td>---</td>
		<td>32 bits</td>
		<td>maximální poziční chyba - otáčky</td>
	</tr>
	<tr>
		<td>F-Type</td>
		<td>Axis 1</td>
		<td bgcolor="#D8E4BC">Feedback</td>
		<td>0x2B00</td>
		<td>11</td>
		<td>0</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Typ zpětné vazby : 1.. Hiperface DSL, 2.. Endat<br>, 4.. Incremental, 6.. BISS, 7.. SSI</td>
	</tr>
	<tr>
		<td>F-Type</td>
		<td>Axis 2</td>
		<td bgcolor="#D8E4BC">Feedback</td>
		<td>0x2C00</td>
		<td>12</td>
		<td>0</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Typ zpětné vazby : 1.. Hiperface DSL, 2.. Endat<br>, 4.. Incremental, 6.. BISS, 7.. SSI</td>
	</tr>
	<tr>
		<td>F-Resolution</td>
		<td>Axis 1</td>
		<td bgcolor="#D8E4BC">Feedback</td>
		<td>0x2B01</td>
		<td>11</td>
		<td>1</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Rozlišení zpětné vazby v rámci jedné otáčky (jen pro čtení pro digitální zpětné vzby 1 a 2)</td>
	</tr>
	<tr>
		<td>F-Resolution</td>
		<td>Axis 2</td>
		<td bgcolor="#D8E4BC">Feedback</td>
		<td>0x2C01</td>
		<td>12</td>
		<td>1</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Rozlišení zpětné vazby v rámci jedné otáčky (jen pro čtení pro digitální zpětné vzby 1 a 2)</td>
	</tr>
	<tr>
		<td>F-IncrEnc</td>
		<td>Axis 1</td>
		<td bgcolor="#D8E4BC">Feedback</td>
		<td>0x2B02</td>
		<td>11</td>
		<td>2</td>
		<td>read-write</td>
		<td>pulses</td>
		<td>32 bits</td>
		<td>Rozlišení inkrementálního snímače</td>
	</tr>
	<tr>
		<td>F-IncrEnc</td>
		<td>Axis 2</td>
		<td bgcolor="#D8E4BC">Feedback</td>
		<td>0x2C02</td>
		<td>12</td>
		<td>2</td>
		<td>read-write</td>
		<td>pulses</td>
		<td>32 bits</td>
		<td>Rozlišení inkrementálního snímače</td>
	</tr>
	<tr>
		<td>F-ExtIncrEnc</td>
		<td></td>
		<td bgcolor="#D8E4BC">Feedback</td>
		<td>0x2B03</td>
		<td>11</td>
		<td>3</td>
		<td>read-write</td>
		<td>pulses</td>
		<td>32 bits</td>
		<td>Rozlišení externího inkrementálního snímače</td>
	</tr>
	<tr>
		<td>F-ResolverPoles</td>
		<td>Axis 1</td>
		<td bgcolor="#D8E4BC">Feedback</td>
		<td>0x2B04</td>
		<td>11</td>
		<td>4</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Počet pólů resolveru (nevyužito - pouze pro<br>rozšiřující desku)</td>
	</tr>
	<tr>
		<td>F-ResolverPoles</td>
		<td>Axis 2</td>
		<td bgcolor="#D8E4BC">Feedback</td>
		<td>0x2C04</td>
		<td>12</td>
		<td>4</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Počet pólů resolveru (nevyužito - pouze pro<br>rozšiřující desku)</td>
	</tr>
	<tr>
		<td>K-Command</td>
		<td>Axis 1</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x3100</td>
		<td>17</td>
		<td>0</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Příkaz bity[1,0]=01 .. SW enable bit[3] = 1 ..<br>Reset chyb</td>
	</tr>
	<tr>
		<td>K-Command</td>
		<td>Axis 2</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x3200</td>
		<td>18</td>
		<td>0</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Příkaz bity[1,0]=01 .. SW enable bit[3] = 1 ..<br>Reset chyb</td>
	</tr>
	<tr>
		<td>K-I</td>
		<td>Axis 1</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x3101</td>
		<td>17</td>
		<td>1</td>
		<td>read-write</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Žádaný proud (proudový režim = 1)</td>
	</tr>
	<tr>
		<td>K-I</td>
		<td>Axis 2</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x3201</td>
		<td>18</td>
		<td>1</td>
		<td>read-write</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Žádaný proud (proudový režim = 1)</td>
	</tr>
	<tr>
		<td>K-V</td>
		<td>Axis 1</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x3102</td>
		<td>17</td>
		<td>2</td>
		<td>read-write</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Žádaná rychlost (rychlostní režim = 2)</td>
	</tr>
	<tr>
		<td>K-V</td>
		<td>Axis 2</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x3202</td>
		<td>18</td>
		<td>2</td>
		<td>read-write</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Žádaná rychlost (rychlostní režim = 2)</td>
	</tr>
	<tr>
		<td>K-P_Angle</td>
		<td>Axis 1</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x3103</td>
		<td>17</td>
		<td>3</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Žádaná poloha - úhel (polohový režim = 3)</td>
	</tr>
	<tr>
		<td>K-P_Angle</td>
		<td>Axis 2</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x3203</td>
		<td>18</td>
		<td>3</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Žádaná poloha - úhel (polohový režim = 3)</td>
	</tr>
	<tr>
		<td>K-P_Revol</td>
		<td>Axis 1</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x3104</td>
		<td>17</td>
		<td>4</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Žádaná poloha - otáčky (polohový režim = 3)</td>
	</tr>
	<tr>
		<td>K-P_Revol</td>
		<td>Axis 2</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x3204</td>
		<td>18</td>
		<td>4</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Žádaná poloha - otáčky (polohový režim = 3)</td>
	</tr>
	<tr>
		<td>K-DigitalOutputForce_Set</td>
		<td>Axis 1</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x3109</td>
		<td>17</td>
		<td>9</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>nastavení výstupů s vyšší prioritou do 1</td>
	</tr>
	<tr>
		<td>K-DigitalOutputForce_Set</td>
		<td>Axis 2</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x3209</td>
		<td>18</td>
		<td>9</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>nastavení výstupů s vyšší prioritou do 1</td>
	</tr>
	<tr>
		<td>K-DigitalOutputForce_Clr</td>
		<td>Axis 1</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x310A</td>
		<td>17</td>
		<td>10</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>nastavení výstupů s vyšší prioritou do 0</td>
	</tr>
	<tr>
		<td>K-DigitalOutputForce_Clr</td>
		<td>Axis 2</td>
		<td bgcolor="#4EFF4E">Command</td>
		<td>0x320A</td>
		<td>18</td>
		<td>10</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>nastavení výstupů s vyšší prioritou do 0</td>
	</tr>
	<tr>
		<td>Monitor-Counter</td>
		<td></td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3300</td>
		<td>19</td>
		<td>0</td>
		<td>read-only</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Hlavní čítač</td>
	</tr>
	<tr>
		<td>aIa</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3301</td>
		<td>19</td>
		<td>1</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Aktuální proud ve fázi A</td>
	</tr>
	<tr>
		<td>aIa</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3401</td>
		<td>20</td>
		<td>1</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Aktuální proud ve fázi A</td>
	</tr>
	<tr>
		<td>aIb</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3302</td>
		<td>19</td>
		<td>2</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Aktuální proud ve fázi B</td>
	</tr>
	<tr>
		<td>aIb</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3402</td>
		<td>20</td>
		<td>2</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Aktuální proud ve fázi B</td>
	</tr>
	<tr>
		<td>aIc</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3303</td>
		<td>19</td>
		<td>3</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Aktuální proud ve fázi C</td>
	</tr>
	<tr>
		<td>aIc</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3403</td>
		<td>20</td>
		<td>3</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Aktuální proud ve fázi C</td>
	</tr>
	<tr>
		<td>aIq</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3306</td>
		<td>19</td>
		<td>6</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Aktuální proud složka Q</td>
	</tr>
	<tr>
		<td>aIq</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3406</td>
		<td>20</td>
		<td>6</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Aktuální proud složka Q</td>
	</tr>
	<tr>
		<td>aId</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3307</td>
		<td>19</td>
		<td>7</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Aktuální proud složka D</td>
	</tr>
	<tr>
		<td>aId</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3407</td>
		<td>20</td>
		<td>7</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Aktuální proud složka D</td>
	</tr>
	<tr>
		<td>aAngle</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3310</td>
		<td>19</td>
		<td>16</td>
		<td>read-only</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Aktuální poloha v rámci otáčky (rozlišení : 32<br>bitů na otáčku)</td>
	</tr>
	<tr>
		<td>aAngle</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3410</td>
		<td>20</td>
		<td>16</td>
		<td>read-only</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Aktuální poloha v rámci otáčky (rozlišení : 32<br>bitů na otáčku)</td>
	</tr>
	<tr>
		<td>aRevol</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3311</td>
		<td>19</td>
		<td>17</td>
		<td>read-only</td>
		<td>1</td>
		<td>32 bits</td>
		<td>Aktuální poloha - počet otáček</td>
	</tr>
	<tr>
		<td>aRevol</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3411</td>
		<td>20</td>
		<td>17</td>
		<td>read-only</td>
		<td>1</td>
		<td>32 bits</td>
		<td>Aktuální poloha - počet otáček</td>
	</tr>
	<tr>
		<td>aSpeed</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3312</td>
		<td>19</td>
		<td>18</td>
		<td>read-only</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Aktuální rychlost motoru</td>
	</tr>
	<tr>
		<td>aSpeed</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3412</td>
		<td>20</td>
		<td>18</td>
		<td>read-only</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Aktuální rychlost motoru</td>
	</tr>
	<tr>
		<td>aSpeedError</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3314</td>
		<td>19</td>
		<td>20</td>
		<td>read-only</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Aktuální regulační odchylka rychlosti</td>
	</tr>
	<tr>
		<td>aSpeedError</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3414</td>
		<td>20</td>
		<td>20</td>
		<td>read-only</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Aktuální regulační odchylka rychlosti</td>
	</tr>
	<tr>
		<td>aAngleError</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x331C</td>
		<td>19</td>
		<td>28</td>
		<td>read-only</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Aktuální regulační odchylka polohy - úhel</td>
	</tr>
	<tr>
		<td>aAngleError</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x341C</td>
		<td>20</td>
		<td>28</td>
		<td>read-only</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Aktuální regulační odchylka polohy - úhel</td>
	</tr>
	<tr>
		<td>aRevolError</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x331D</td>
		<td>19</td>
		<td>29</td>
		<td>read-only</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Aktuální regulační odchylka polohy - otáčky</td>
	</tr>
	<tr>
		<td>aRevolError</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x341D</td>
		<td>20</td>
		<td>29</td>
		<td>read-only</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Aktuální regulační odchylka polohy - otáčky</td>
	</tr>
	<tr>
		<td>aDriveStatus</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3325</td>
		<td>19</td>
		<td>37</td>
		<td>read-only</td>
		<td>--</td>
		<td>32 bits</td>
		<td>Stav servozesilovače : bit[0] = 1 .. Enabled, bit[1]<br>= 1 .. HW Enable signal, bit[2] = 1 .. Software enable, bit[3] = 1 .. Brake released, bit [4] = 1 .. No error, bit[5] = 1 .. Initialization finished, bit[6]<br>= 1 ..fieldbus mode, ..............</td>
	</tr>
	<tr>
		<td>aDriveStatus</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3425</td>
		<td>20</td>
		<td>37</td>
		<td>read-only</td>
		<td>--</td>
		<td>32 bits</td>
		<td>Stav servozesilovače : bit[0] = 1 .. Enabled, bit[1]<br>= 1 .. HW Enable signal, bit[2] = 1 .. Software enable, bit[3] = 1 .. Brake released, bit [4] = 1 .. No error, bit[5] = 1 .. Initialization finished, bit[6]<br>= 1 ..fieldbus mode, ..............</td>
	</tr>
	<tr>
		<td>aDriveError</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3326</td>
		<td>19</td>
		<td>38</td>
		<td>read-only</td>
		<td>--</td>
		<td>32 bits</td>
		<td>Chyba servozesilovače (viz manuál)</td>
	</tr>
	<tr>
		<td>aDriveError</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3426</td>
		<td>20</td>
		<td>38</td>
		<td>read-only</td>
		<td>--</td>
		<td>32 bits</td>
		<td>Chyba servozesilovače (viz manuál)</td>
	</tr>
	<tr>
		<td>aDriveWarning</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3327</td>
		<td>19</td>
		<td>39</td>
		<td>read-only</td>
		<td>--</td>
		<td>32 bits</td>
		<td>Varování (nevyužito)</td>
	</tr>
	<tr>
		<td>aDriveWarning</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3427</td>
		<td>20</td>
		<td>39</td>
		<td>read-only</td>
		<td>--</td>
		<td>32 bits</td>
		<td>Varování (nevyužito)</td>
	</tr>
	<tr>
		<td>AnInput</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3328</td>
		<td>19</td>
		<td>40</td>
		<td>read-only</td>
		<td>0,1%</td>
		<td>32 bits</td>
		<td>Analogový vstup 1</td>
	</tr>
	<tr>
		<td>AnInput</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3428</td>
		<td>20</td>
		<td>40</td>
		<td>read-only</td>
		<td>0,1%</td>
		<td>32 bits</td>
		<td>Analogový vstup 2</td>
	</tr>
	<tr>
		<td>VoltDCLink</td>
		<td></td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3329</td>
		<td>19</td>
		<td>41</td>
		<td>read-only</td>
		<td>V</td>
		<td>32 bits</td>
		<td>Napětí meziobvodu</td>
	</tr>
	<tr>
		<td>OnChipTemp</td>
		<td></td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x332A</td>
		<td>19</td>
		<td>42</td>
		<td>read-only</td>
		<td>deg</td>
		<td>32 bits</td>
		<td>Teplota procesoru</td>
	</tr>
	<tr>
		<td>ec_SetPointAngle</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x332B</td>
		<td>19</td>
		<td>43</td>
		<td>read-only</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Požadovaná poloha v rámci otáčky - řízení přes<br>sběrnici</td>
	</tr>
	<tr>
		<td>ec_SetPointAngle</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x342B</td>
		<td>20</td>
		<td>43</td>
		<td>read-only</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Požadovaná poloha v rámci otáčky - řízení přes<br>sběrnici</td>
	</tr>
	<tr>
		<td>ec_SetPointRevol</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x332C</td>
		<td>19</td>
		<td>44</td>
		<td>read-only</td>
		<td>1</td>
		<td>32 bits</td>
		<td>Požadovaná poloha počet otáček - řízení přes<br>sběrnici</td>
	</tr>
	<tr>
		<td>ec_SetPointRevol</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x342C</td>
		<td>20</td>
		<td>44</td>
		<td>read-only</td>
		<td>1</td>
		<td>32 bits</td>
		<td>Požadovaná poloha počet otáček - řízení přes<br>sběrnici</td>
	</tr>
	<tr>
		<td>ec_control</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x332D</td>
		<td>19</td>
		<td>45</td>
		<td>read-only</td>
		<td>1</td>
		<td>32 bits</td>
		<td>Řídící registr - řízení přes sběrnici</td>
	</tr>
	<tr>
		<td>ec_control</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x342D</td>
		<td>20</td>
		<td>45</td>
		<td>read-only</td>
		<td>1</td>
		<td>32 bits</td>
		<td>Řídící registr - řízení přes sběrnici</td>
	</tr>
	<tr>
		<td>ec_currentSetPoint</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x332E</td>
		<td>19</td>
		<td>46</td>
		<td>read-only</td>
		<td>1</td>
		<td>32 bits</td>
		<td>Žádaný proud - řízení přes sběrnici</td>
	</tr>
	<tr>
		<td>ec_currentSetPoint</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x342E</td>
		<td>20</td>
		<td>46</td>
		<td>read-only</td>
		<td>1</td>
		<td>32 bits</td>
		<td>Žádaný proud - řízení přes sběrnici</td>
	</tr>
	<tr>
		<td>ec_currentLimit</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x332F</td>
		<td>19</td>
		<td>47</td>
		<td>read-only</td>
		<td>1</td>
		<td>32 bits</td>
		<td>Proudové omezení - řízení přes sběrnici</td>
	</tr>
	<tr>
		<td>ec_currentLimit</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x342F</td>
		<td>20</td>
		<td>47</td>
		<td>read-only</td>
		<td>1</td>
		<td>32 bits</td>
		<td>Proudové omezení - řízení přes sběrnici</td>
	</tr>
	<tr>
		<td>Digital_Inputs</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3330</td>
		<td>19</td>
		<td>48</td>
		<td>read-only</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Digitální vstupy : bit[0] .. IN1,bit[1] .. IN3,bit[2]<br>.. IN5,bit[3] .. IN7</td>
	</tr>
	<tr>
		<td>Digital_Inputs</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3430</td>
		<td>20</td>
		<td>48</td>
		<td>read-only</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Digitální vstupy : bit[0] .. IN2,bit[1] .. IN4,bit[2]<br>.. IN6,bit[3] .. IN8</td>
	</tr>
	<tr>
		<td>Motor_temperature</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3331</td>
		<td>19</td>
		<td>49</td>
		<td>read-only</td>
		<td>Ohm</td>
		<td>32 bits</td>
		<td>Odpor teplotního čidla motoru (pouze pro digitální zpětnou vazbu s připojeným teplotním<br>čidlem)</td>
	</tr>
	<tr>
		<td>Motor_temperature</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3431</td>
		<td>20</td>
		<td>49</td>
		<td>read-only</td>
		<td>Ohm</td>
		<td>32 bits</td>
		<td>Odpor teplotního čidla motoru (pouze pro<br>digitální zpětnou vazbu s připojeným teplotním čidlem)</td>
	</tr>
	<tr>
		<td>rIq</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3332</td>
		<td>19</td>
		<td>50</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Žádaný proud (vstup do proudového regulátoru)</td>
	</tr>
	<tr>
		<td>rIq</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3432</td>
		<td>20</td>
		<td>50</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Žádaný proud (vstup do proudového regulátoru)</td>
	</tr>
	<tr>
		<td>Ia_rms</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3333</td>
		<td>19</td>
		<td>51</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Efektivní hodnota proudu Ia</td>
	</tr>
	<tr>
		<td>Ia_rms</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3433</td>
		<td>20</td>
		<td>51</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Efektivní hodnota proudu Ia</td>
	</tr>
	<tr>
		<td>Ib_rms</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3334</td>
		<td>19</td>
		<td>52</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Efektivní hodnota proudu Ib</td>
	</tr>
	<tr>
		<td>Ib_rms</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3434</td>
		<td>20</td>
		<td>52</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Efektivní hodnota proudu Ib</td>
	</tr>
	<tr>
		<td>Ic_rms</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3335</td>
		<td>19</td>
		<td>53</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Efektivní hodnota proudu Ic</td>
	</tr>
	<tr>
		<td>Ic_rms</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3435</td>
		<td>20</td>
		<td>53</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Efektivní hodnota proudu Ic</td>
	</tr>
	<tr>
		<td>aI2t</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3337</td>
		<td>19</td>
		<td>55</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Hodnota I2t</td>
	</tr>
	<tr>
		<td>aI2t</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3437</td>
		<td>20</td>
		<td>55</td>
		<td>read-only</td>
		<td>mA</td>
		<td>32 bits</td>
		<td>Hodnota i2t</td>
	</tr>
	<tr>
		<td>rAngle</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3338</td>
		<td>19</td>
		<td>56</td>
		<td>read-only</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Žádaná hodnota polohy - v rámci otáčky (vstup<br>polohového regulátoru)</td>
	</tr>
	<tr>
		<td>rAngle</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3438</td>
		<td>20</td>
		<td>56</td>
		<td>read-only</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Žádaná hodnota polohy - v rámci otáčky (vstup<br>polohového regulátoru)</td>
	</tr>
	<tr>
		<td>rRevol</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3339</td>
		<td>19</td>
		<td>57</td>
		<td>read-only</td>
		<td>1</td>
		<td>32 bits</td>
		<td>Žádaná hodnota polohy - počet otáček (vstup<br>polohového regulátoru)</td>
	</tr>
	<tr>
		<td>rRevol</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3439</td>
		<td>20</td>
		<td>57</td>
		<td>read-only</td>
		<td>1</td>
		<td>32 bits</td>
		<td>Žádaná hodnota polohy - počet otáček (vstup<br>polohového regulátoru)</td>
	</tr>
	<tr>
		<td>rSpeed</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x333A</td>
		<td>19</td>
		<td>58</td>
		<td>read-only</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Žádaná rychlost (vstup rychlostního regulátoru)</td>
	</tr>
	<tr>
		<td>rSpeed</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x343A</td>
		<td>20</td>
		<td>58</td>
		<td>read-only</td>
		<td>rpm</td>
		<td>32 bits</td>
		<td>Žádaná rychlost (vstup rychlostního regulátoru)</td>
	</tr>
	<tr>
		<td>DSL_status</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x333B</td>
		<td>19</td>
		<td>59</td>
		<td>read-only</td>
		<td>bit</td>
		<td>32 bits</td>
		<td>Stav DSL enkodéru</td>
	</tr>
	<tr>
		<td>DSL_status</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x343B</td>
		<td>20</td>
		<td>59</td>
		<td>read-only</td>
		<td>bit</td>
		<td>32 bits</td>
		<td>Stav DSL enkodéru</td>
	</tr>
	<tr>
		<td>DO</td>
		<td>Axis 1</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x333C</td>
		<td>19</td>
		<td>60</td>
		<td>read-write</td>
		<td>bit</td>
		<td>32 bits</td>
		<td>Digitální výstupy: bit[0] .. Out1, bit[1] .. Out3,<br>bit[2] .. Out5</td>
	</tr>
	<tr>
		<td>DO</td>
		<td>Axis 2</td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x343C</td>
		<td>20</td>
		<td>60</td>
		<td>read-write</td>
		<td>bit</td>
		<td>32 bits</td>
		<td>Digitální výstupy: bit[0] .. Out2, bit[1] .. Out4,<br>bit[2] .. Out6</td>
	</tr>
	<tr>
		<td>C-PackeTime</td>
		<td></td>
		<td bgcolor="#8CAF46">Monitoring</td>
		<td>0x3340</td>
		<td>19</td>
		<td>64</td>
		<td>read-only</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Měřený čas mezi pakety při řízení po sběrnici</td>
	</tr>
	<tr>
		<td>Acc</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3900</td>
		<td>25</td>
		<td>0</td>
		<td>read-write</td>
		<td>pginc/s2</td>
		<td>32 bits</td>
		<td>Žádané zrychlení pohybu [ inc/s2 ] .. Viz funkční<br>manuál</td>
	</tr>
	<tr>
		<td>Acc</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A00</td>
		<td>26</td>
		<td>0</td>
		<td>read-write</td>
		<td>pginc/s2</td>
		<td>32 bits</td>
		<td>Žádané zrychlení pohybu [ inc/s2 ] .. Viz funkční<br>manuál</td>
	</tr>
	<tr>
		<td>Dec</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3901</td>
		<td>25</td>
		<td>1</td>
		<td>read-write</td>
		<td>pginc/s2</td>
		<td>32 bits</td>
		<td>Žádané zpomalení pohybu [ inc/s2 ] .. Viz<br>funkční manuál</td>
	</tr>
	<tr>
		<td>Dec</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A01</td>
		<td>26</td>
		<td>1</td>
		<td>read-write</td>
		<td>pginc/s2</td>
		<td>32 bits</td>
		<td>Žádané zpomalení pohybu [ inc/s2 ] .. Viz<br>funkční manuál</td>
	</tr>
	<tr>
		<td>APosAngle</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3902</td>
		<td>25</td>
		<td>2</td>
		<td>read-only</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Aktuální poloha na výstupu pg .. Viz funkční<br>manuál</td>
	</tr>
	<tr>
		<td>APosAngle</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A02</td>
		<td>26</td>
		<td>2</td>
		<td>read-only</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Aktuální poloha na výstupu pg .. Viz funkční<br>manuál</td>
	</tr>
	<tr>
		<td>APosRevol</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3903</td>
		<td>25</td>
		<td>3</td>
		<td>read-only</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Aktuální poloha na výstupu pg .. Viz funkční<br>manuál</td>
	</tr>
	<tr>
		<td>APosRevol</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A03</td>
		<td>26</td>
		<td>3</td>
		<td>read-only</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Aktuální poloha na výstupu pg .. Viz funkční<br>manuál</td>
	</tr>
	<tr>
		<td>DPosAngle</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3904</td>
		<td>25</td>
		<td>4</td>
		<td>read-write</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Cílová poloha .. Viz funkční manuál</td>
	</tr>
	<tr>
		<td>DPosAngle</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A04</td>
		<td>26</td>
		<td>4</td>
		<td>read-write</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Cílová poloha .. Viz funkční manuál</td>
	</tr>
	<tr>
		<td>DPosRevol</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3905</td>
		<td>25</td>
		<td>5</td>
		<td>read-write</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Cílová poloha .. Viz funkční manuál</td>
	</tr>
	<tr>
		<td>DPosRevol</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A05</td>
		<td>26</td>
		<td>5</td>
		<td>read-write</td>
		<td>inc</td>
		<td>32 bits</td>
		<td>Cílová poloha .. Viz funkční manuál</td>
	</tr>
	<tr>
		<td>ASpeed</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3906</td>
		<td>25</td>
		<td>6</td>
		<td>read-only</td>
		<td>pginc/s</td>
		<td>32 bits</td>
		<td>Aktuální rychlost na výstupu pg .. Viz funkční<br>manuál</td>
	</tr>
	<tr>
		<td>ASpeed</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A06</td>
		<td>26</td>
		<td>6</td>
		<td>read-only</td>
		<td>pginc/s</td>
		<td>32 bits</td>
		<td>Aktuální rychlost na výstupu pg .. Viz funkční<br>manuál</td>
	</tr>
	<tr>
		<td>PosSpeed</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3907</td>
		<td>25</td>
		<td>7</td>
		<td>read-write</td>
		<td>pginc/s</td>
		<td>32 bits</td>
		<td>Žádaná rychlost v polohovém módu .. Viz<br>funkční manuál</td>
	</tr>
	<tr>
		<td>PosSpeed</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A07</td>
		<td>26</td>
		<td>7</td>
		<td>read-write</td>
		<td>pginc/s</td>
		<td>32 bits</td>
		<td>Žádaná rychlost v polohovém módu .. Viz<br>funkční manuál</td>
	</tr>
	<tr>
		<td>Speed</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3908</td>
		<td>25</td>
		<td>8</td>
		<td>read-write</td>
		<td>pginc/s</td>
		<td>32 bits</td>
		<td>Žádaná rychlost v rychlostním módu .. Viz<br>funkční manuál</td>
	</tr>
	<tr>
		<td>Speed</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A08</td>
		<td>26</td>
		<td>8</td>
		<td>read-write</td>
		<td>pginc/s</td>
		<td>32 bits</td>
		<td>Žádaná rychlost v rychlostním módu .. Viz<br>funkční manuál</td>
	</tr>
	<tr>
		<td>Mode</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3909</td>
		<td>25</td>
		<td>9</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Režim generátoru profilu 0 = rychlostní režim, 1<br>= polohový režim, 2 = (pouze pro čtení) zpomalování v polohovém režimu .. Viz manuál</td>
	</tr>
	<tr>
		<td>Mode</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A09</td>
		<td>26</td>
		<td>9</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Režim generátoru profilu 0 = rychlostní režim, 1<br>= polohový režim, 2 = (pouze pro čtení) zpomalování v polohovém režimu .. Viz manuál</td>
	</tr>
	<tr>
		<td>Rdy</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x390A</td>
		<td>25</td>
		<td>10</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Signalizace polohování: 1 = dosažena cílová<br>poloha .. Viz funkční manuál</td>
	</tr>
	<tr>
		<td>Rdy</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A0A</td>
		<td>26</td>
		<td>10</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Signalizace polohování: 1 = dosažena cílová<br>poloha .. Viz funkční manuál</td>
	</tr>
	<tr>
		<td>Type</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x390B</td>
		<td>25</td>
		<td>11</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Typ rychlostního profilu : 0 = harmonic non symetric, 1 = harmonic symetric, 2 = full harmonic, 3 = trapezoidal .. Viz funkční manuál</td>
	</tr>
	<tr>
		<td>Type</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A0B</td>
		<td>26</td>
		<td>11</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Typ rychlostního profilu : 0 = harmonic non symetric, 1 = harmonic symetric, 2 = full harmonic, 3 = trapezoidal .. Viz funkční manuál</td>
	</tr>
	<tr>
		<td>BitsPerRevol</td>
		<td>Axis 1</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x390C</td>
		<td>25</td>
		<td>12</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Počet bitů na otáčku pro vnitřní výpočty pg. Ovlivňuje rozlišení rychlostí a zrychlení<br>(zpomalení) .. Viz funkční manuál</td>
	</tr>
	<tr>
		<td>BitsPerRevol</td>
		<td>Axis 2</td>
		<td bgcolor="#E26A09">PG</td>
		<td>0x3A0C</td>
		<td>26</td>
		<td>12</td>
		<td>read-write</td>
		<td>-</td>
		<td>32 bits</td>
		<td>Počet bitů na otáčku pro vnitřní výpočty pg.<br>Ovlivňuje rozlišení rychlostí a zrychlení (zpomalení) .. Viz funkční manuál</td>
	</tr>
</table>
