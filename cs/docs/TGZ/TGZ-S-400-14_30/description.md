##3D náhled
![3D pohled – strana I/O](img/IOside.webp){: style="width:70%;" }
<br>
<br>
![3D pohled – strana motoru](img/MotSide.webp){: style="width:70%;" }

##Konektory
___
### Strana komunikace/ethernet/ethercat
___

![Konektory ENET/ECAT/LogicPWR](../../common/img/TGZ-S-400-14_30_enetCon.png){: style="width:60%;" }


<div class="grid cards" markdown>

-   **X1 - Napájení řídicí části**

    ---
	Pohled zezadu (strana vodičů)   
	
	![1941040000](../../common/img/1941040000.webp){: style="width:60%;" }   
	
	![1941040000 – pohled 2](../../common/img/1941040000_1.webp){: style="width:60%;" }	

-    Weidmüller BCZ 3.81/05/180F SN OR BX

	---

	--8<-- "common/X1_24V_5pin_BCZ.md"
	
	!!! warning "Odrušení přívodu"
	
		Věnujte prosím pozornost instalaci odrušovacího toroidu dle [návodu](../../common/logicPWR.md#LogicPWR_EMI).

</div>

___
### Strana CAN/IO/SD
___

![Konektory IO/CAN/SD](../../common/img/TGZ-S-400-14_30_IO.png){: style="width:60%;" }

<div class="grid cards" markdown>

-   **X8 - Digitální I/O, analogové vstupy**

    ---
	Pohled zezadu (strana kabelu)   
	
	![Zapojení konektoru X8](../../common/img/1277370000.svg){: style="width:100%;" }
	3D pohled zezadu   
	
	![Zapojení konektoru X8 – 3D pohled](../../common/img/1277370000_1.svg){: style="width:100%;" }
	Pohled zepředu (strana TGZ)   
	
	![Zapojení konektoru X8 – čelní pohled](../../common/img/1277370000_2.svg){: style="width:100%;" }

	Detailní soupis parametrů 
	[digitálních vstupů DI1-8](../../common/commonHW_DI.md#commonDI1-8), 
	[digitálních výstupů DO1-6](../../common/commonHW_DO.md#commonDO1-6) a 
	[analogových vstupů AI1-2](../../common/commonHW_AI.md#commonAI1-2) 
	naleznete v sekci [Společný HW](../../common/commonHW_DI.md#commonDI1-8).
	

-    Weidmüller B2CF 3.50/22/180 SN OR BX

	---

	--8<-- "common/X8_IO_22pin_B2CF.md"
	
	!!! warning "Pozor"	
	
		Pro správnou funkci DI(1-6) je potřeba připojit alespoň jedno z VCC DO (pin 11 a 12). Vstupy DI7,8 jsou nezávislé na napájecím napětí DO VCC a fungují korektně i bez něj.
	
-   **X9 - MicroSD karta**

    ---
![Slot pro kartu microSD](../../common/img/uSD.png){: style="width:60%;" }

-    Použijte standardní microSD kartu. Karta je součástí dodávky servozesilovače TGZ. Více informací naleznete v sekci [SD karty](../TGZ_SW/SD/SD.md#SDparams).

-   **X10 - CAN**

    ---
	Pohled zezadu (strana kabelu)   
	![Konektor CAN](../../common/img/1277270000.svg){: style="width:25%;" }
	
	3D pohled zezadu   
	![Konektor CAN](../../common/img/1277270000_1.svg){: style="width:45%;" }
	
	Pohled zepředu (strana TGZ)   
	![Konektor CAN](../../common/img/1277270000_2.svg){: style="width:35%;" }

-    Weidmüller B2CF 3.50/04/180 SN OR BX

    ---

	--8<-- "common/X10_CAN_4pin_B2CF.md"
	
	Další informace o HW provedení sběrnice CAN naleznete v sekci [Sběrnice CAN](../../common/commonHW_CAN.md#commonCAN).
	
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
### Strana FB/motor
___

![Konektory motoru a zpětné vazby](../../common/img/TGZ-S-400-14_30_FBconns.png){: style="width:60%;" }

<div class="grid cards" markdown>

-   **X5 - Externí enkodér (FBE)**

    ---
	Pohled zezadu (strana kabelu) 	
	![Konektor FBE](../../common/img/1277320000.svg){: style="width:60%;" }
	
	3D pohled zezadu   
	![Konektor FBE](../../common/img/1277320000_1.svg){: style="width:60%;" }
	
	Pohled zepředu (strana TGZ)   
	![Konektor FBE](../../common/img/1277320000_2.svg){: style="width:60%;" }	

-    Weidmüller B2CF 3.50/12/180 SN OR BX

	---

	--8<-- "common/X5_FBE_12pin_B2CF.md"
	
	Další informace ohledně externí zpětné vazby naleznete v sekci [Zpětná vazba FBE](../../common/commonHW_FBE.md#commonFBE).

-   **X6 - Zpětná vazba - osa 1**

    ---
	
	Pohled zezadu (strana kabelu) 	
	![Konektor FB1](../../common/img/1277290000.svg){: style="width:50%;" }
	
	3D pohled zezadu   
	![Konektor FB1](../../common/img/1277290000_1.svg){: style="width:50%;" }
	
	Pohled zepředu (strana TGZ)   
	![Konektor FB1](../../common/img/1277290000_2.svg){: style="width:50%;" }

-    Weidmüller B2CF 3.50/08/180 SN OR BX

    ---

	--8<-- "common/X6_FB1_8pin_B2CF.md"
	
	Další informace ohledně zpětné vazby 1 naleznete v sekci [Zpětná vazba FB1, FB2](../../common/commonHW_FB12.md#commonFB12).
	
-   **X7 - Zpětná vazba - osa 2**

    ---
	
	Pohled zezadu (strana kabelu) 	
	![Konektor FB2](../../common/img/1277290000.svg){: style="width:50%;" }
	
	3D pohled zezadu   
	![Konektor FB2](../../common/img/1277290000_1.svg){: style="width:50%;" }
	
	Pohled zepředu (strana TGZ)   
	![Konektor FB2](../../common/img/1277290000_2.svg){: style="width:50%;" }

-    Weidmüller B2CF 3.50/08/180 SN OR BX

    ---

	--8<-- "common/X7_FB2_8pin_B2CF.md"
	
	Další informace ohledně zpětné vazby 2 naleznete v sekci [Zpětná vazba FB1, FB2](../../common/commonHW_FB12.md#commonFB12).
	
	!!! note "Poznámka"
	
		Servozesilovač TGZ-S-400 je jednoosý. Konektor X7 se běžně nezapojuje.
	
-   **X4 - Motorový konektor**

    ---
	
	![Motorový konektor](../../common/img/1095720000.svg){: style="width:70%;" }
	
	!!! info "Statická motorová brzda"

		Další informace ohledně použití motorové brzdy se servozesilovačem TGZ naleznete v sekci [Standardní brzda](../../common/commonHW_StandardBrake.md#StandardBrakeDesc).

-    Weidmüller BLZ 7.62HP/06/180F

    ---

	--8<-- "common/X4_M1_6pin_SLS.md"

	!!! warning "Orientace konektoru"
	
		Pozor na správnou orientaci konektoru při zapojování kabeláže.	
	
-   **X2 - Napájení silové části**

    ---
	
	![Napájecí konektor](../../common/img/1095780000.svg){: style="width:100%;" }
	
	Konektor X2 je standardně dodáván včetně propojovacích vodičů v konfiguraci pro použítí interního brzdného odporu.
	
	![Napájecí konektor](../../common/img/1095780000jumper.svg){: style="width:100%;" }   
	
	V případě použití externího brzdného rezistoru je nutné odstranit propojovací vodiče a rezistor připojit dle [schématu](schematic.md).	

-    Weidmüller  BLZ 7.62HP/12/180F

    ---

	--8<-- "common/X2_PWR_12pin_BLZ.md"
	

</div>


