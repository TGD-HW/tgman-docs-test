##Struktura UDP dat
První dva bajty dat jsou identifikátor.
Konstantní dva znaky jsou „GT“ `0x4754`.
Následující bajty označené jako Byte `0`, `1` atd. v následující tabulce představují vlastní příkazy a data.
Popis je níže.

<table>
	<tr>
		<td bgcolor="#005050"><b><i></i></b></td>
		<td bgcolor="#005050"><b><i>byte 0</i></b></td>
		<td bgcolor="#005050"><b><i>byte 1</i></b></td>
		<td bgcolor="#005050"><b><i>byte 2</i></b></td>
		<td bgcolor="#005050"><b><i>byte 3</i></b></td>
		<td bgcolor="#005050"><b><i>byte 4</i></b></td>
		<td bgcolor="#005050"><b><i>byte 5</i></b></td>
		<td bgcolor="#005050"><b><i>byte 6</i></b></td>
		<td bgcolor="#005050"><b><i>byte 7</i></b></td>
	</tr>
	<tr>
		<td bgcolor="#D9D9D9">požadavek (m -&gt; sl)</td>
		<td bgcolor="#D9D9D9">1 – čtení 32bitového registru</td>
		<td bgcolor="#BDD7EE">group #</td>
		<td bgcolor="#BDD7EE">param#</td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
	</tr>
	<tr>
		<td bgcolor="#F2F2F2">odpověď (sl -&gt; m)</td>
		<td bgcolor="#F2F2F2">1 (OK)</td>
		<td bgcolor="#DDEBF7">group #</td>
		<td bgcolor="#DDEBF7">param#</td>
		<td bgcolor="#C6E0B4">OK</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">data</td>
	</tr>
	<tr>
		<td bgcolor="#F2F2F2">odpověď (sl -&gt; m)</td>
		<td bgcolor="#F2F2F2">1 (Err)</td>
		<td bgcolor="#DDEBF7">group #</td>
		<td bgcolor="#DDEBF7">param#</td>
		<td bgcolor="#F07C7C">err</td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
	</tr>
	<tr>
		<td bgcolor="#D9D9D9">požadavek (m -&gt; sl)</td>
		<td bgcolor="#D9D9D9">2 – zápis 32bitového registru</td>
		<td bgcolor="#BDD7EE">group #</td>
		<td bgcolor="#BDD7EE">param#</td>
		<td bgcolor="#D9D9D9">data</td>
		<td bgcolor="#D9D9D9">data</td>
		<td bgcolor="#D9D9D9">data</td>
		<td bgcolor="#D9D9D9">data</td>
		<td bgcolor="#D9D9D9"></td>
	</tr>
	<tr>
		<td bgcolor="#F2F2F2">odpověď (sl -&gt; m)</td>
		<td bgcolor="#F2F2F2">2 (OK)</td>
		<td bgcolor="#DDEBF7">group #</td>
		<td bgcolor="#DDEBF7">param#</td>
		<td bgcolor="#C6E0B4">OK</td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
	</tr>
	<tr>
		<td bgcolor="#F2F2F2">odpověď (sl -&gt; m)</td>
		<td bgcolor="#F2F2F2">2 (Err)</td>
		<td bgcolor="#DDEBF7">group #</td>
		<td bgcolor="#DDEBF7">param#</td>
		<td bgcolor="#F07C7C">err</td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
	</tr>
	<tr>
		<td bgcolor="#D9D9D9">požadavek (m -&gt; sl)</td>
		<td bgcolor="#D9D9D9">3 – čtení souvislé oblasti 32bitových registrů</td>
		<td bgcolor="#BDD7EE">group #</td>
		<td bgcolor="#BDD7EE">param#</td>
		<td bgcolor="#D9D9D9">number</td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
	</tr>
	<tr>
		<td bgcolor="#F2F2F2">odpověď (sl -&gt; m)</td>
		<td bgcolor="#F2F2F2">3 (OK)</td>
		<td bgcolor="#DDEBF7">group #</td>
		<td bgcolor="#DDEBF7">param#</td>
		<td bgcolor="#C6E0B4">OK</td>
		<td bgcolor="#F2F2F2">number</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">...</td>
	</tr>
	<tr>
		<td bgcolor="#F2F2F2">odpověď (sl -&gt; m)</td>
		<td bgcolor="#F2F2F2">3 (Err)</td>
		<td bgcolor="#DDEBF7">group #</td>
		<td bgcolor="#DDEBF7">param#</td>
		<td bgcolor="#F07C7C">err</td>
		<td bgcolor="#F2F2F2"># OK</td>
		<td bgcolor="#F2F2F2">data /?</td>
		<td bgcolor="#F2F2F2">data /?</td>
		<td bgcolor="#F2F2F2">...</td>
	</tr>
	<tr>
		<td bgcolor="#D9D9D9">požadavek (m -&gt; sl)</td>
		<td bgcolor="#D9D9D9">4 – zápis souvislé oblasti 32bitových registrů</td>
		<td bgcolor="#BDD7EE">group #</td>
		<td bgcolor="#BDD7EE">param#</td>
		<td bgcolor="#D9D9D9">number</td>
		<td bgcolor="#D9D9D9">data</td>
		<td bgcolor="#D9D9D9">data</td>
		<td bgcolor="#D9D9D9">data</td>
		<td bgcolor="#D9D9D9">...</td>
	</tr>
	<tr>
		<td bgcolor="#F2F2F2">odpověď (sl -&gt; m)</td>
		<td bgcolor="#F2F2F2">4 (OK)</td>
		<td bgcolor="#DDEBF7">group #</td>
		<td bgcolor="#DDEBF7">param#</td>
		<td bgcolor="#C6E0B4">OK</td>
		<td bgcolor="#F2F2F2">number</td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
	</tr>
	<tr>
		<td bgcolor="#F2F2F2">odpověď (sl -&gt; m)</td>
		<td bgcolor="#F2F2F2">4 (Err)</td>
		<td bgcolor="#DDEBF7">group #</td>
		<td bgcolor="#DDEBF7">param#</td>
		<td bgcolor="#F07C7C">err</td>
		<td bgcolor="#F2F2F2"># OK</td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
		<td bgcolor="#F2F2F2"></td>
	</tr>
	<tr>
		<td bgcolor="#F8CBAD">požadavek (m -&gt; sl)</td>
		<td bgcolor="#F8CBAD">11 – čtení souvislé oblasti osciloskopu</td>
		<td bgcolor="#BDD7EE">a.offs_L</td>
		<td bgcolor="#BDD7EE">a.offs_H</td>
		<td bgcolor="#D9D9D9">number</td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
	</tr>
	<tr>
		<td bgcolor="#FCE4D6">odpověď (sl -&gt; m)</td>
		<td bgcolor="#FCE4D6">11 (OK)</td>
		<td bgcolor="#DDEBF7">a.offs_L</td>
		<td bgcolor="#DDEBF7">a.offs_H</td>
		<td bgcolor="#C6E0B4">OK</td>
		<td bgcolor="#F2F2F2">number</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">...</td>
	</tr>
	<tr>
		<td bgcolor="#FCE4D6">odpověď (sl -&gt; m)</td>
		<td bgcolor="#FCE4D6">11 (Err)</td>
		<td bgcolor="#DDEBF7">a.offs_L</td>
		<td bgcolor="#DDEBF7">a.offs_H</td>
		<td bgcolor="#F07C7C">err</td>
		<td bgcolor="#F2F2F2"># OK</td>
		<td bgcolor="#F2F2F2">data /?</td>
		<td bgcolor="#F2F2F2">data /?</td>
		<td bgcolor="#F2F2F2">...</td>
	</tr>
</table>

| Název       | Význam                                                                                   |
|-------------|------------------------------------------------------------------------------------------|
| group #     | Číslo skupiny parametrů                                                                  |
| param #     | Číslo parametru ve skupině                                                               |
| OK          | Zápis/Čtení OK ("= 0 ")                                                                   |
| Err         | Chybový kód ("≠ 0" 1 = chybný příkaz 2 = neplatná adresa, 3 = RO / mimo dosah, 4 = chyba v datovém firmwaru) |
| Number      | Číslo parametru (Int32) in a contiguous area                                              |
| # OK        | Číslo úspěšně zapsaného parametru                                                        |
| a.offs      | Ofset v oblasti 32bitových registrů (jeden 32bitový registr)                             |

Popis jednotlivých registrů s informacemi o `group #` a `param #` najdete [ZDE](../../TGZ/TGZ_SW/GUI/parameters.md#GUIbasicParams)

**Žádost (master -> slave)**
Minimální délka dat UDP je pro čtení 2 + 3 bajty a 2 + 4 bajty pro zápis.
Paket může obsahovat několik požadavků.
Maximální celková délka paketu je 1470 bajtů + 2 (+2 označuje část identifikátoru).   

**Odezva (slave -> master)**
Příkaz, počet parametrů a číslo parametru ve skupině jsou stejné jako v případě žádosti.
Pro práci se spojitou oblastí registrů je nutné použít počet parametrů.
Délka odpovědi na požadavek na čtení je prodloužena o 4 bajtovou hodnotu parametru.
Odpověď na požadavek na zápis se rozšíří o výsledek write: = 0 - write OK, ≠ 0 - write error code.
Odpovědi jsou také seskupeny do jednoho paketu.
Master musí navrhnout aplikaci tak, aby bylo možné odesílat odpovědi s jedním paketem o celkové délce max. 2 + 1 470 bajtů (2+ označuje sekci identifikátoru).

##Příklad komunikace
*Požadavek*

<table>
    <tr>
        <td bgcolor="#005050" style="color: #FFFFFF;">identifier</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">identifier</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">write</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">group</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">element</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">data</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">data</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">data</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">data</td>
    </tr>
    <tr>
        <td bgcolor="#DDEBF7"><b>0x47</b></td>
        <td bgcolor="#DDEBF7"><b>0x54</b></td>
        <td bgcolor="#FFFF00"><b>0x02</b></td>
        <td bgcolor="#C2D69B">0x03</td>
        <td bgcolor="#FABF8F">0x90</td>
        <td bgcolor="#D9D9D9">0x90</td>
        <td bgcolor="#D9D9D9">0x12</td>
        <td bgcolor="#D9D9D9">0x34</td>
        <td bgcolor="#D9D9D9">0x11</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td bgcolor="#005050" style="color: #FFFFFF;">read</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">group</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">element</td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td bgcolor="#FFFF00"><b>0x01</b></td>
        <td bgcolor="#C2D69B">0x02</td>
        <td bgcolor="#FABF8F">0x45</td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
    </tr>
</table>

*Odpověď*

<table>
    <tr>
        <td bgcolor="#005050" style="color: #FFFFFF;">identifier</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">identifier</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">write</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">number</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">group</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">status</td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
    </tr>
    <tr>
        <td bgcolor="#ddebf7"><b>0x47</b></td>
        <td bgcolor="#ddebf7"><b>0x54</b></td>
        <td bgcolor="#ffff00"><b>0x02</b></td>
        <td bgcolor="#d9d9d9">0x03</td>
        <td bgcolor="#d9d9d9">0x90</td>
        <td bgcolor="#d9d9d9">0x00</td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
        <td></td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td bgcolor="#005050" style="color: #FFFFFF;">read</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">group</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">element</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">status</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">data</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">data</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">data</td>
        <td bgcolor="#005050" style="color: #FFFFFF;">data</td>
    </tr>
    <tr>
        <td></td>
        <td></td>
        <td bgcolor="#ffff00"><b>0x01</b></td>
        <td bgcolor="#d9d9d9">0x02</td>
        <td bgcolor="#d9d9d9">0x45</td>
        <td bgcolor="#d9d9d9">0x00</td>
        <td bgcolor="#d9d9d9">0x72</td>
        <td bgcolor="#d9d9d9">0x12</td>
        <td bgcolor="#d9d9d9">0x34</td>
        <td bgcolor="#d9d9d9">0x56</td>
    </tr>
</table>

*Struktura dat UDP pro čtení textové zprávy*

<table>
	<tr>
		<td bgcolor="#005050" style="color: #FFFFFF;"><b><i></i></b></td>
		<td bgcolor="#005050" style="color: #FFFFFF;"><b><i>byte 0</i></b></td>
		<td bgcolor="#005050" style="color: #FFFFFF;"><b><i>byte 1</i></b></td>
		<td bgcolor="#005050" style="color: #FFFFFF;"><b><i>byte 2</i></b></td>
		<td bgcolor="#005050" style="color: #FFFFFF;"><b><i>byte 3</i></b></td>
		<td bgcolor="#005050" style="color: #FFFFFF;"><b><i>byte 4</i></b></td>
		<td bgcolor="#005050" style="color: #FFFFFF;"><b><i>byte 5</i></b></td>
		<td bgcolor="#005050" style="color: #FFFFFF;"><b><i>byte 6</i></b></td>
		<td bgcolor="#005050" style="color: #FFFFFF;"><b><i>byte 7</i></b></td>
		<td bgcolor="#005050" style="color: #FFFFFF;"><b><i>byte 8</i></b></td>
	</tr>
	<tr>
		<td bgcolor="#D9D9D9">požadavek (m -&gt; sl)</td>
		<td bgcolor="#D9D9D9">41 – čtení zpráv</td>
		<td bgcolor="#DAEEF3">a.off</td>
		<td bgcolor="#FBD4B4">number</td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
		<td bgcolor="#D9D9D9"></td>
	</tr>
	<tr>
		<td bgcolor="#F2F2F2">odpověď (sl -&gt; m)</td>
		<td bgcolor="#F2F2F2">41 (OK)</td>
		<td bgcolor="#DAEEF3">a.off</td>
		<td bgcolor="#FBD4B4">number</td>
		<td bgcolor="#92D050">OK</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">...</td>
	</tr>
	<tr>
		<td bgcolor="#F2F2F2">odpověď (sl -&gt; m)</td>
		<td bgcolor="#F2F2F2">41 (Err)</td>
		<td bgcolor="#DAEEF3">a.off</td>
		<td bgcolor="#FBD4B4">number</td>
		<td bgcolor="#E5B8B7">err</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">data</td>
		<td bgcolor="#F2F2F2">...</td>
	</tr>
</table>

| parametr | význam                                                                |
|----------|-----------------------------------------------------------------------|
| a.off    | offset první zprávy (řádku) 0..255                                    |
| number   | počet po sobě jdoucích zpráv (řádků) v telegramu 1..4 (délka zprávy je 256 bajtů) |
