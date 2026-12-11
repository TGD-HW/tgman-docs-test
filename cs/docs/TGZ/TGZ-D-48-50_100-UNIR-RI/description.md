##3D náhled
![TGZ-D-48-50/100-UNIR-RI – strana s motorovými konektory](img/MotSide.webp){: style="width:70%;" }   
<br>
<br>
![TGZ-D-48-50/100-UNIR-RI – strana s konektory I/O](img/IOside.webp){: style="width:70%;" }   

##Popis komunikace, vstupů/výstupů a ovládání
###Komunikační rozhraní
- Ethernet 100/1000 Mb/s s UDP protokolem, určen pro záznam parametrů, monitorování, testování, ale také online ovládání.
- CAN bus protokol lze upravit podle požadavků zákazníka.
- Ethernet 100/1000 Mb/s s volitelným protokolem, naprogramovaný v hradlovém poli a určený pro připojení rychlých průmyslových sběrnic pro řízení v reálném čase.
  V současné době je toto rozhraní vybaveno protokolem EtherCAT (pouze pro standardní firmware); podle požadavků zákazníka lze upravit na jiný typ protokolu.
- RS422 / RS485, přenos dat přes nepoužívané rozhraní zpětné vazby servomotoru.
  Může být použit pro komunikaci se zařízeními založenými na standardu RS422 nebo RS485 (enkodér, gyroskop, nadřazené řízení, jiný systém atd.).
  Toto rozhraní umožňuje vysokorychlostní komunikaci až 20 Mbit/s.
  
###Vstupy / výstupy
Vestavné servozesilovače TGZ v tomto provedení mají 8 digitálních vstupů, 6 digitálních výstupů, 2 vstupy pro teplotní čidlo PT1000, jeden obecný analogový vstup 0-10 V a 3 vstupy pro připojení Hall čidel (1 osa).
Tyto vstupy/výstupy je možné číst/ovládat pomocí uživatelského programu (jazyk C).
Digitální výstupy lze ovládat i přes ovládací servisní software TGZ GUI.

| I/O     | Typ              | Počet | Hodnota                                             |
|---------|------------------|--------|----------------------------------------------------|
| vstup   | analogový        | 1      | 0-10 V                                             |
| vstup   | termistor        | 2      | standard PT1000                                    |
| vstup   | Hall             | 3      | 5-30 V 										   |
| vstup   | izolovaný digitální | 8   | 0-24 V (0-10 V low/13-24 V high), 10 mA          |
| výstup  | izolovaný digitální | 6   | 5-24 V, 300 mA / max. výstup                     |

Servozesilovač má čtyři zpětnovazební rozhraní, které mají široké využití.
Kromě zpětné vazby motoru je lze použít k připojení zařízení pracujících na principu standardu RS422 nebo RS485.

| Typ   | Standard              | Rozhraní                         | Příklady připojení možných zařízení                                                                                               |
|-------|-----------------------|----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| FB1   | RS422/RS485           | Hiperface DSL, EnDat 2.2, SSI, BISS | Absolutní magnetický / optický enkodér, inkrementální magnetický / optický enkodér s Hallovými senzory [^2], gyroskop              |
| FB2   | RS422/RS485           | Hiperface DSL, EnDat 2.2, SSI, BISS | Absolutní magnetický / optický enkodér, inkrementální magnetický / optický enkodér s Hallovými senzory [^2], gyroskop              |
| FE[^1]   | RS422/RS485           | Hiperface DSL, EnDat 2.2, SSI, BISS | Absolutní magnetický / optický enkodér, inkrementální magnetický / optický enkodér s Hallovými senzory [^2], gyroskop              |
| FB3[^1]  | 2 × full-duplex RS422 | -                                | Řídicí systém                                                                                                                     |
| FB4    | Resolver				 | Analogový                              | Možnost připojení různých typů resolverů                                                                                     |

[^1]: Tento typ pracuje pouze s upraveným firmwarem. Jeho použití se doporučuje vždy konzultovat s výrobcem.
[^2]: Hallovy senzory musí být připojeny k digitálním vstupům pomocí speciálního převodníku úrovní, viz. [Převodník Hall-TGZ](../../ETC/TGHall/description.md#TGhall_1).

- Hiperface DSL - digitální komunikace, senzory jsou vyráběny s rozlišením 15 až 24 bitů na otáčku (vícerychlostní provedení - 4 096 otáček).
  Tento typ zpětné vazby se používá pro motory s jediným konektorem nebo kabelem.
- EnDat 2.2 - digitální komunikace, senzory jsou vyráběny s rozlišením 18 až 25 bitů na otáčku (vícerychlostní provedení - 4 096 otáček).
- SSI - enkodéry se synchronním systémovým rozhraním.
- BISS - senzory s protokolem BISS-C.

###Řízení
Servozesilovače TGZ je možno řídit:

- digitální ovládání přes EtherCAT, CAN-bus (točivý moment, otáčky, polohové profily atd.) A přes Ethernet UDP protokol;
- uživatelský program (jazyk C) - digitální vstupy, analogové napětí atd.

##Konektory
___
### Strana komunikace/ethernet/ethercat
___

![TGZ-D-48-50/100-UNIR-RI – strana s konektory ENET/ECAT/LogicPWR](../../common/img/TGZ-D-48-50_100-UNIR-RI_enetCon.webp){: style="width:80%;" }

<div class="grid cards" markdown>

-   **X1 - Napájení řídicí části**

    ---
	Pohled zezadu (strana vodičů)   
	
	![1941040000](../../common/img/1941040000.webp){: style="width:60%;" }   
	
	![1941040000 – pohled 2](../../common/img/1941040000_1.webp){: style="width:60%;" }	

-    Weidmüller BCZ 3.81/05/180F SN OR BX

	---

	--8<-- "common/X1_24V_5pin_BCZ_D4850.md"
	
	!!! warning "Odrušení přívodu"
	
		Věnujte prosím pozornost instalaci odrušovacího toroidu dle [návodu](../../common/logicPWR.md#LogicPWR_EMI).

-   **X16 - Zpětná vazba 4 - resolver**

    ---
    ![Molex CLIK-Mate 5031490800](../../common/img/5031490800.webp){: style="width:70%;" }
	
-    Molex CLIK-Mate 5031490800 - doporučené krimpovací kontakty [Molex 502579](https://www.molex.com/en-us/part-list/502579) [^3]

    --8<-- "common/X16_RES_8pin_ClikMate.md"
	
	Bližší popis [resolveru](../../common/commonHW_UNIR_RES.md#common_UNIR_RES_desc) naleznete v sekci [Společný HW](../../common/commonHW_UNIR_RES.md#common_UNIR_RES_desc).		

-   **X11 - Zpětná vazba 3 - RS422**

    ---
    ![Molex CLIK-Mate 5031491000](../../common/img/5031491000.svg){: style="width:70%;" }
	
-    Molex CLIK-Mate 5031491000 - doporučené krimpovací kontakty [Molex 502579](https://www.molex.com/en-us/part-list/502579) [^3]

    --8<-- "common/X11_FB3_10pin_ClikMate.md"
	
	!!! warning "Pozor"	
		Při použití tohoto typu zpětné vazby se ujistěte, že používáte vhodný TGZ firmware, který tyto funkce podporuje.

-   **X12 - Ethernet UDP - servisní**

    ---
    ![Molex CLIK-Mate 5031490800](../../common/img/5031490800.webp){: style="width:70%;" }
	
-    Molex CLIK-Mate 5031490800 - doporučené krimpovací kontakty [Molex 502579](https://www.molex.com/en-us/part-list/502579) [^3]

    --8<-- "common/X12_UDP_8pin_ClikMate.md"

-   **X13 - EtherCAT 2 - Fieldbus out**

    ---
    ![Molex CLIK-Mate 5031490800](../../common/img/5031490800.webp){: style="width:70%;" }
	
-    Molex CLIK-Mate 5031490800 - doporučené krimpovací kontakty [Molex 502579](https://www.molex.com/en-us/part-list/502579) [^3]

    --8<-- "common/X12_UDP_8pin_ClikMate.md"

-   **X14 - EtherCAT 1 - Fieldbus in**

    ---
    ![Molex CLIK-Mate 5031490800](../../common/img/5031490800.webp){: style="width:70%;" }
	
-    Molex CLIK-Mate 5031490800 - doporučené krimpovací kontakty [Molex 502579](https://www.molex.com/en-us/part-list/502579) [^3]

    --8<-- "common/X12_UDP_8pin_ClikMate.md"

</div>


___
### Strana CAN/IO/SD
___

![Konektory IO/CAN/SD](../../common/img/TGZ-D-48-50_100-UNIR-RI_IO.webp){: style="width:80%;" }

<div class="grid cards" markdown>

-   **X7 - Hall + Analogové vstupy**

    ---
	![HALL + AIN + PT1000](../../common/img/5031491200.svg){: style="width:70%;" }

-    Molex CLIK-Mate 5031491200 - doporučené krimpovací kontakty [Molex 502579](https://www.molex.com/en-us/part-list/502579) [^3]

	---

	--8<-- "common/X7_AIN_HALL_12pin_ClikMate.md"
	
	Popis funkce [Hallových vstupů](../../common/commonHW_UNIR_HALL.md#common_UNIR_HALL_usage) naleznete v sekci [Společný HW](../../common/commonHW_UNIR_HALL.md#common_UNIR_HALL_desc).	
	
-   **X8 - Digitální I/O**

    ---
	![Konektory ENET/ECAT/LogicPWR](../../common/img/5031491800.svg){: style="width:100%;" }

-    Molex CLIK-Mate 5031491800 - doporučené krimpovací kontakty [Molex 502579](https://www.molex.com/en-us/part-list/502579) [^3]

	---

	--8<-- "common/X8_DIO_18pin_ClikMate.md"
	
	Detailní soupis parametrů 
	[digitálních vstupů DI1-8](../../common/commonHW_DI_RI.md#commonDI1-8_RI) a
	[digitálních výstupů DO1-6](../../common/commonHW_DO.md#commonDO1-6) 
	naleznete v sekci [Společný HW](../../common/commonHW_DI_RI.md#commonDI1-8_RI).
		
-   **X9 - MicroSD slot**

    ---
	![Slot pro kartu microSD](../../common/img/uSD.png){: style="width:40%;" }

-   V servozesilovačích typu "RI" není primárně doporučeno používat microSD slot u zařízení, kde se předpokládají velké vibrace.
	SD karta není u těchto verzí součástí dodávky.
	Pro více informací ohledně SD karet navštivte sekci [SD karty](../TGZ_SW/SD/SD.md#SDparams).

-   **X10 - CAN**

    ---
	
	![Konektor CAN](../../common/img/5031490800.webp){: style="width:70%;" }

-    Molex CLIK-Mate 5031490800 - doporučené krimpovací kontakty [Molex 502579](https://www.molex.com/en-us/part-list/502579) [^3]

    ---

	--8<-- "common/X10_CAN_8pin_ClikMate.md"
	
-	**LED displej**

	---
	
	![LED displej](../../common/img/TGZ_LED.png){: style="width:60%;" }
	
-	LED displej signalizuje stavy viz. [Význam stavových indikátorů TGZ](../TGZ_SW/LED/description.md#LED_sigs)

-	**LED signalizace**

	---
	
	![LED signalizace](../../common/img/statusLedsECAT.svg){: style="width:100%;" }
	
-	LED diody

	---
	
	--8<-- "common/LEDsigAx12.md"
	
	Kompletní popis významu stavových LED diod naleznete zde: [Význam stavových indikátorů TGZ](../TGZ_SW/LED/description.md#LED_sigs)

</div>

   
___
### Strana motor/feedback
___

![Konektory zpětné vazby](../../common/img/TGZ-D-48-50_100-UNIR-RI_FBconns.webp){: style="width:80%;" }

<div class="grid cards" markdown>

-   **X4 - Externí enkodér (FBE)**

    ---
	
	![Konektor FBE](../../common/img/5031491200.svg){: style="width:80%;" }

-    Molex CLIK-Mate 5031491200 - doporučené krimpovací kontakty [Molex 502579](https://www.molex.com/en-us/part-list/502579) [^3]

	---

	--8<-- "common/X4_FBE_12pin_ClikMate.md"
	
	Další informace ohledně externí zpětné vazby naleznete v sekci [Zpětná vazba FBE](../../common/commonHW_FBE.md#commonFBE).

-   **X5 - Zpětná vazba - osa 1**

    ---
	
	![Konektor FB1](../../common/img/5031491000.svg){: style="width:80%;" }

-    Molex CLIK-Mate 5031491000 - doporučené krimpovací kontakty [Molex 502579](https://www.molex.com/en-us/part-list/502579) [^3]

    ---

	--8<-- "common/X5_FB1_10pin_ClikMate.md"
	
	Další informace ohledně zpětné vazby 1 naleznete v sekci [Zpětná vazba FB1, FB2](../../common/commonHW_FB12.md#commonFB12).
	
	
-   **X6 - Zpětná vazba - osa 2**

    ---
	
	![Konektor FB2](../../common/img/5031491000.svg){: style="width:80%;" }

-    Molex CLIK-Mate 5031491000 - doporučené krimpovací kontakty [Molex 502579](https://www.molex.com/en-us/part-list/502579) [^3]

    ---

	--8<-- "common/X6_FB2_10pin_ClikMate.md"
	
	Další informace ohledně zpětné vazby 1 naleznete v sekci [Zpětná vazba FB1, FB2](../../common/commonHW_FB12.md#commonFB12).

-   **X2 - Napájení výkonové části (DC bus)**

    ---
	![Pružinová svorka DC sběrnice](../../common/img/2636-1103.svg){: style="width:60%;" }

-    Wago push-in svorky

    ---

	--8<-- "common/X2_DCbus_3pin_wago_2636.md"
	
	!!! info "Poznámka"
	
		Při použití jemně laněného vodiče (licna) lze použít průřez až&nbsp;25&nbsp;mm<sup>2</sup>
		
	!!! warning "Regenerativní brzdění"
	
		V případě, že pohon není napájen z akumulátoru (např. Li-ion bateriový pack) 
		je u strojů s větší kinetickou energií nutné zajistit její zmaření např. v odporovém tělese pomocí brzdné jednotky.
	
-   **X3.1 - Motorový konektor - osa 1**

    ---
	
	![Konektor motoru 1](../../common/img/2626-1104.svg){: style="width:70%;" }

-    Wago push-in svorky

    ---

	--8<-- "common/X3_M1_4pin_wago_2626.md"
	
	!!! note "Doporučený průřez"
		V případě pevného vodiče je možné použití průřezu až 10 mm<sup>2</sup>
	
-   **X3.2 - Motorový konektor - osa 2**

    ---
	
	![Konektor motoru 2](../../common/img/2626-1104.svg){: style="width:70%;" }

-    Wago push-in svorky

    ---

	--8<-- "common/X4_M2_4pin_wago_2626.md"
	
	!!! note "Doporučený průřez"
		V případě pevného vodiče je možné použití průřezu až 10 mm<sup>2</sup>
		
-   **XBR - Připojení brzdy - osa 1 a 2**

    ---
	
	![Konektor brzdy](../../common/img/1017470000.svg){: style="width:70%;" }
	
	!!! info "Statická motorová brzda"

		Další informace ohledně použití motorové brzdy se servozesilovačem TGZ naleznete v sekci [Standardní brzda](../../common/commonHW_StandardBrake.md#StandardBrakeDesc).		

-    Weidmüller BLF 5.00HC/06/180F SN OR BX

    ---

	--8<-- "common/XBR_BR_6pin_BLF.md"
		

</div>

[^3]: Při krimpování a zapojování konektorů systému Molex CLIK-Mate postupujte dle [Aplikačního návodu Molex CLIK-Mate](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/applicationspecificationspdf/503/503149/AS-503149-001-001.pdf) a použijte krimpovací nástroj [2002187400](https://www.molex.com/en-us/products/part-detail/2002187400).