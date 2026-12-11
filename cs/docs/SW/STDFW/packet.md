Popis komunikace průmyslové sběrnice EtherCAT.

##Distribuované hodiny (DC)
Funkce distribuovaných hodin (DC) je podporována. Perioda synchronizovaného signálu 1 musí být nastavena na stejnou periodu jako komunikační perioda PDO.

##Procesní datové objekty (PDO) {#ECAT_PDO}
Ethercat master může použít následující komunikační periody PDO: 250us, 500us, 1000us, 2000us, (50us pro konkrétní konfiguraci).
Servopohon používá fixní mapování PDO, které je popsáno v tabulce níže. Délka PDO je 44 bajtů.

**Výstup PDO pro servopohon**

<table style="text-align: left;">
<tr>
		<td><b>Název</b></td>
		<td><b>Typ</b></td>
		<td><b>Popis</b></td>
	</tr>
	<tr>
		<td rowspan="5">PositionSetPoint_1 or<br>SpeedSetPoint_1</td>
		<td rowspan="5">Signed 64bit integer</td>
		<td><b>Poziční režim (3):</b></td>
	</tr>
	<tr>
		<td>Žádaná poloha pro servopohon 1. Rozlišení 32 bitů/ot.<br>Příklad :<br>1.5 otáčky :<br>6442450944 = 0x0000000180000000<br>-1.5 otáčky :<br>-6442450944 = 0xFFFFFFFE80000000</td>
	</tr>
	<tr>
		<td><b>Rychlostní režim (10):</b></td>
	</tr>
	<tr>
		<td>Žádaná rychlost pro servopohon 1.<br>Rozlišení 1 ot/min ~ 2^32<br>Příklad 500 ot/min :<br>2147483648000 = 0x1F4 0000 0000</td>
	</tr>
	<tr>
		<td>-500 ot/min :<br>-2147483648000 = 0xFFFF FE0C 0000 0000</td>
	</tr>
	<tr>
		<td>control_1</td>
		<td>Unsigned 32bit integer</td>
		<td>Ovládací příkazy pro servopohon 1.<br>Bit0 .. Vymazat chyby.<br>Bit1 .. Povolení výkonového stupně.<br>Bit28 .. Digitální výstup 1<br>Bit29 .. Digitální výstup 3<br>Bit30 .. Digitální výstup 5</td>
	</tr>
	<tr>
		<td>currentSetPoint_1</td>
		<td>Signed 16bit integer</td>
		<td>Žádaný proud pro servopohon 1.<br>IqSetPoint = currentSetPoint_1 * M-Ipeak / 32767</td>
	</tr>
	<tr>
		<td>currentLimit_1</td>
		<td>Unsigned 16bit integer</td>
		<td>Omezení proudu pro servopohon 1.<br>IqLim = (32767 - currentLimit_1)* M-Ipeak / 32767<br>32767 .. plné omezení<br>0 .. bez omezení (maximální proud = M- Ipeak)</td>
	</tr>
	<tr>
		<td rowspan="13">positionSetPoint_2<br>or<br>speedSetPoint_2</td>
		<td rowspan="13">Signed 64bit integer</td>
		<td>Poziční režim (3):<br>Žádaná poloha pro servopohon 2.</td>
	</tr>
	<tr>
		<td>Rozlišení 32 bitů/ot.</td>
	</tr>
	<tr>
		<td>Příklad pozičního režimu (0x3):</td>
	</tr>
	<tr>
		<td>1.5 otáčky :</td>
	</tr>
	<tr>
		<td>6442450944 = 0x0000000180000000</td>
	</tr>
	<tr>
		<td>-1.5 otáčky :</td>
	</tr>
	<tr>
		<td>-6442450944 = 0xFFFFFFFE80000000</td>
	</tr>
	<tr>
		<td><b>Rychlostní režim (10):</b></td>
	</tr>
	<tr>
		<td>Žádaná rychlost pro servopohon 2.</td>
	</tr>
	<tr>
		<td>Rozlišení 1 ot/min ~ 2^32</td>
	</tr>
	<tr>
		<td rowspan="3">Příklad :<br>500 ot/min :<br>2147483648000 = 0x1F4 0000 0000<br>-500 ot/min :<br>-2147483648000 = 0xFFFF FE0C 0000 0000</td>
	</tr>
	<tr>
	</tr>
	<tr>
	</tr>
	<tr>
		<td>control_2</td>
		<td>Unsigned 32bit integer</td>
		<td>Ovládací příkazy pro servopohon 2.<br>Bit0 .. Vymazat chyby.<br>Bit1 .. Enable power -stage.<br>Bit28 .. Digitální výstup 2<br>Bit29 .. Digitální výstup 4<br>Bit30 .. Digitální výstup 6</td>
	</tr>
	<tr>
		<td>currentSetPoint_2</td>
		<td>Signed 16bit integer</td>
		<td>Žádaný proud pro servopohon 2.<br>IqSetPoint = currentSetPoint_2 * M-Ipeak / 32767</td>
	</tr>
	<tr>
		<td>currentLimit_2</td>
		<td>Unsigned 16bit integer</td>
		<td>Omezení proudu pro servopohon 2.<br>IqLim = (32767 - currentLimit_2)* M-Ipeak / 32767<br>32767 .. plné omezení<br>0 .. bez omezení (maximální proud = M- Ipeak)</td>
	</tr>
	<tr>
		<td>Reserved_1</td>
		<td>Unsigned 32bit integer</td>
		<td></td>
	</tr>
	<tr>
		<td>Reserved_2</td>
		<td>Unsigned 32bit integer</td>
		<td></td>
	</tr>
	<tr>
		<td>Reserved_3</td>
		<td>Unsigned 32bit integer</td>
		<td></td>
	</tr>
</table>

**Vstup PDO od servopohonu**

<table style="text-align: left;">
		<tr>
		<td colspan="2"><b>Název</b></td>
		<td colspan="2"><b>Typ</b></td>
		<td colspan="3"><b>Popis</b></td>
	</tr>
	<tr>
		<td colspan="2">positionActValue_1</td>
		<td colspan="2">Signed 64bit integer</td>
		<td colspan="3">Aktuální pozice servopohonu 1.<br>Rozlišení 32 bitů/ot.<br></tr>
		<tr>
			<td colspan="2">positionActValue_2</td>
			<td colspan="2">Signed 64bit integer</td>
			<td colspan="3">Aktuální pozice servopohonu 2.<br>Rozlišení 32 bitů/ot.<br></tr>
			<tr>
				<td colspan="2">positionActValueExt</td>
				<td colspan="2">Signed 32bit integer</td>
				<td colspan="3">Externí pozice zpětné vazby E.</td>
			</tr>
			<tr>
				<td colspan="2">status_1</td>
				<td colspan="2">Unsigned 32bit integer</td>
				<td colspan="3">Stav servopohonu 1.<br>Bit0 .. Výkonový stupeň povolen – pod<br>napětím.<br>Bit1 .. aktivní HW enable.<br>Bit2 .. aktivní Software enable.<br>Bit3 .. brzda motoru uvolněna.<br>Bit4 .. Žádná chyba.<br>Bit5 .. Inicializace.<br>Bit6 .. režim Fieldbus.<br>Bit28 .. Digitální vstup 1<br>Bit29 .. Digitální vstup 3<br>Bit30 .. Digitální vstup 5<br>Bit31 .. Digitální vstup 7</td>
			</tr>
			<tr>
				<td colspan="2">status_2</td>
				<td colspan="2">Unsigned 32bit integer</td>
				<td colspan="3">Stav servopohonu 2.<br>Bit0 .. Výkonový stupeň povolen – pod<br>napětím<br>Bit1 .. aktivní HW enable.<br>Bit2 .. aktivní Software enable.<br>Bit3 .. brzda motoru uvolněna.<br>Bit4 .. Žádná chyba.<br>Bit5 .. Inicializace.<br>Bit6 .. režim Fieldbus.<br>Bit28 .. Digitální vstup 2<br>Bit29 .. Digitální vstup 4<br>Bit30 .. Digitální vstup 6<br>Bit31 .. Digitální vstup 8</td>
			</tr>
			<tr>
				<td colspan="2">analogInput_1</td>
				<td colspan="2">Unsigned 16bit integer</td>
				<td colspan="3">Aktuální hodnota analogového vstupu 1.<br>0 .. 0V , 32767 .. 10V</td>
			</tr>
			<tr>
				<td colspan="2">analogInput_2</td>
				<td colspan="2">Unsigned 16bit integer</td>
				<td colspan="3">Aktuální hodnota analogového vstupu 2.<br>0 .. 0V , 32767 .. 10V</td>
			</tr>
			<tr>
				<td colspan="2">currentqActValue_1</td>
				<td colspan="2">Signed 16bit integer</td>
				<td colspan="3">-32768 .. -M-Ipeak, 32767 .. M-Ipeak<br>I = 32767 * currentqActValue / M-Ipeak</td>
			</tr>
			<tr>
				<td colspan="2">currentqActValue_2</td>
				<td colspan="2">Signed 16bit integer</td>
				<td colspan="3">-32768 .. -M-Ipeak, 32767 .. M-Ipeak<br>I = 32767 * currentqActValue / M-Ipeak</td>
			</tr>
			<tr>
				<td colspan="2">mappedParameter_1</td>
				<td colspan="2">Unsigned 32 bit integer</td>
				<td colspan="3">Hodnota registru definovaná v parametru C-MapingPar1</td>
			</tr>
			<tr>
				<td colspan="2">mappedParameter_2</td>
				<td colspan="2">Unsigned 32 bit integer</td>
				<td colspan="3">Hodnota registru definovaná v parametru C- MapingPar2</td>
			</tr>
		</table>
		
##Servisní datové objekty (SDO)
Pro SDO se používá protokol CAN Open over EtherCat.

<table>
	<tr>
		<td></td>
		<td><b>Schránka - výstup</b></td>
		<td><b>Schránka - vstup</b></td>
	</tr>
	<tr>
		<td>Byte 0</td>
		<td colspan="2">Datová délka (Low Byte)</td>
	</tr>
	<tr>
		<td>Byte 1</td>
		<td colspan="2">Datová délka (High Byte)</td>
	</tr>
	<tr>
		<td>Byte 2</td>
		<td colspan="2">Adresa (Low Byte)</td>
	</tr>
	<tr>
		<td>Byte 3</td>
		<td colspan="2">Adresa (High Byte)</td>
	</tr>
	<tr>
		<td>Byte 4</td>
		<td colspan="2">Bit 0 až 5: Kanál<br>Bit 6 až 7: Priorita</td>
	</tr>
	<tr>
		<td rowspan="2">Byte 5</td>
		<td colspan="2">Bit 0 až 3: Typ =<br>3 : Can přes EtherCAT</td>
	</tr>
	<tr>
		<td colspan="2">Bit 4 až 7: Rezervováno</td>
	</tr>
	<tr>
		<td>Byte 6</td>
		<td colspan="2">číslo PDO (pouze s přenosem PDO, Bit 0 = LSB čísla PDO, viz. Byte 7 pro MSB)</td>
	</tr>
	<tr>
		<td rowspan="3">Byte 7</td>
		<td colspan="2">Bit 0: MSB čísla PDO, viz Byte 6</td>
	</tr>
	<tr>
		<td colspan="2">Bit 1 až 3: Rezervováno</td>
	</tr>
	<tr>
		<td>Bit 4 až 7: konkrétní typ CoE =<br>2 : požadavek SDO</td>
		<td>Bit 4 až 7: konkrétní typ CoE=<br>3: odpověď SDO</td>
	</tr>
	<tr>
		<td rowspan="3">Byte 8</td>
		<td colspan="2">Control-Byte v CAN datovém bloku:</td>
	</tr>
	<tr>
		<td>Write access 0x2? .. 4byte</td>
		<td>Write: OK 0x2? Error 0x80</td>
	</tr>
	<tr>
		<td>Read access 0x4? .. 4byte</td>
		<td>Read: OK 0x4? Error 0x80</td>
	</tr>
	<tr>
		<td>Byte 9</td>
		<td colspan="2">Nižší Byte čísla objektu CAN (číslo parametru)</td>
	</tr>
	<tr>
		<td>Byte 10</td>
		<td colspan="2">Vyšší Byte čísla objektu CAN (číslo skupiny parametrů)</td>
	</tr>
	<tr>
		<td>Byte 11</td>
		<td colspan="2">Subindex podle specifikace CANopen (nepoužívá se)</td>
	</tr>
	<tr>
		<td>Byte 12</td>
		<td colspan="2">Data (Nejnižší Byte)</td>
	</tr>
	<tr>
		<td>Byte 13</td>
		<td colspan="2">Data</td>
	</tr>
	<tr>
		<td>Byte 14</td>
		<td colspan="2">Data</td>
	</tr>
	<tr>
		<td>Byte 15</td>
		<td colspan="2">Data (Nejvyšší Byte)</td>
	</tr>
</table>

##Registry

| Název | Popis |
|---|---|
| C-ID  | TGZ EtherCat alias. |
| C-SetCycleTime | Parametr C-SetCycleTime musí být nastaven na správnou hodnotu komunikační periody EtherCatu. |
| C-SyncTime | Skutečná naměřená perioda generovaného synchronizovaného signálu - jen pro distribuované hodiny (DC). |
| C-MapingPar1 | Adresa parametru zvoleného pro PDO mapování 1. |
| C-MapingPar2 | Adresa parametru zvoleného pro PDO mapování 2. |
| Monitoring-PacketTime | Skutečná naměřená perioda mezi EtherCat packety. |
