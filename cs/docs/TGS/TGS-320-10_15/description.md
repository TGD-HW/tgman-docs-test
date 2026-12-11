<!--
# Popis zařízení   

## Konektory
-->
##3D náhled
![3D pohled – strana I/O](img/IOside.svg){: style="width:70%;" }
<br>
<br>
![3D pohled – strana zpětné vazby](img/MotSide.svg){: style="width:70%;" }

##Konektory
___
### Strana AC IN
___

![Konektor vstupu AC](../../common/img/TGS-320-10_15_ACside.png){: style="width:70%;" }


<div class="grid cards" markdown>

-   **X1 - Vstupní fázové napětí**

    ---
	
	![Napájecí konektor](../../common/img/1778078.svg){: style="width:60%;" }

-    Phoenix PC 5/ 3-STCL1-7,62

	---
	
	--8<-- "common/X1_ACIN_PC5.md"

</div>

___
### Strana LED signalizace
___


![LED diody](../../common/img/TGS-320-10_15_LEDSide.png){: style="width:70%;" }

<div class="grid cards" markdown>

-	**stavové LED**

	---
	
	![Stavové LED](img/LEDs.svg){: style="width:100%;" }
	
-	LED diody

	---
	
	Status LED zrcadlí stav výstupních stavových kontaktů.
	Když je TGS připraven a nemá žádný chybový stav (přehřátí, přepětí, podpětí), svítí zelená LED.
	V opačném případě svítí červená LED.

</div>
   
   
___
### Strana výstup DC bus, Ready, Error
___

![Konektory motoru a zpětné vazby](../../common/img/TGS-320-10_15_DCbusSide.png){: style="width:70%;" }

<div class="grid cards" markdown>

-   **X2 - Výstup DC silového napájení**

    ---
	
	![Konektor výstupu DC](../../common/img/1778120.svg){: style="width:85%;" }
	
	Konektor X2 je standardně dodáván včetně propojovacích vodičů v konfiguraci pro použítí s interním brzdným odporem.   
	
	![Napájecí konektor](../../common/img/1778120jumper.svg){: style="width:100%;" }   
	
	V případě použití externího brzdného rezistoru je nutné odstranit propojovací vodiče a rezistor připojit dle [schématu](schematic.md).   
	
	![Konektor výstupu DC](../../common/img/TGS-320_Rb.png){: style="width:85%;" }	

-    Phoenix PC 5/ 8-STCL1-7,62

	---

	--8<-- "common/X2_DC_8pin_PC5.md"

-   **X3 - Kontrolní výstupy**

    ---
	
	![Digitální výstup](../../common/img/1792790000.svg){: style="width:50%;" }

-    Weidmüller BCZ 3.81/04/180 SN BK BX

    ---

	--8<-- "common/X2_DO_4pin_BCZ.md"
	
	
	Výstupy RDY a ERR se chovají jako kontakty relé s maximálním přípustným externím napájením 28 VDC a maximálním zatížením 700 mA.
	Nejčastěji se používají pro signalizaci poruchy napájecího modulu do nadřazeného systému.
	
	| **Kontakt sepnut** | **Stav** | **Popis** |
	| :---: | :---: | :---: |
	| RDY | TGS OK | Modul nezaznamenal chybu, napětí i teploty jsou v pořádku |
	| ERR | TGS chyba | Modul zaznamenal jednu nebo více chyb |
	
</div>


