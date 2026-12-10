##3D view
![3D view AC IN](img/IOside.webp){: style="width:80%;" }
<br>
<br>
![3D view DCOUT](img/MotSide.webp){: style="width:80%;" }

##Connectors
___
### AC IN side view
___

![AC IN connector](../../common/img/TGS-320-10_15_ACside.png){: style="width:70%;" }


<div class="grid cards" markdown>

-   **X1 - Network connector**

    ---
	
	![PWR connector](../../common/img/1778078.svg){: style="width:60%;" }

-    Phoenix PC 5/ 3-STCL1-7,62

	---
	
	--8<-- "common/X1_ACIN_PC5.md"

</div>

___
### Status LEDs side view
___


![LEDs](../../common/img/TGS-320-10_15_LEDSide.png){: style="width:70%;" }

<div class="grid cards" markdown>

-	**status LEDs**

	---
	
	![status LEDs](img/LEDs.svg){: style="width:100%;" }
	
-	LED diodes

	---
	
	LED diodes are mirroring status of the control output contacts.
	When the TGS is ready, and has no error status (overtemperature, overvoltage, undervoltage) the green LED is on.
	Otherwise the red LED is on.

</div>
   
___
### DC bus, control output side
___

![Motor/Feedback connectors](../../common/img/TGS-320-10_15_DCbusSide.png){: style="width:70%;" }

<div class="grid cards" markdown>

-   **X2 - DCbus out connector**

    ---
	
	![DCout connector](../../common/img/1778120.svg){: style="width:85%;" }
	
	The X2 connector comes with jumper wires prepared for use with the internal chopper resistor.
	
	![DCout connector 2](../../common/img/1778120jumper.svg){: style="width:100%;" }   
	
	If an external chopper (brake) resistor is used, the jumper wires must be removed and the resistor connected according to the [schematic](schematic.md).		
	
	![DCout connector 3](../../common/img/TGS-320_Rb.png){: style="width:85%;" }	

-    Phoenix PC 5/ 8-STCL1-7,62

	---

	--8<-- "common/X2_DC_8pin_PC5.md"

-   **X3 - Control output connector**

    ---
	
	![DO](../../common/img/1792790000.svg){: style="width:50%;" }

-    Weidmüller BCZ 3.81/04/180 SN BK BX

    ---

	--8<-- "common/X2_DO_4pin_BCZ.md"
	
	The RDY and ERR outputs behave similar to relay contacts with a maximum allowable external power supply voltage of 28 VDC and a maximum load of 700 mA. 
	They are most commonly used for signaling a power module fault to a higher-level system.
	
	| **Contact closed** | **Status** | **Description** |
	| :---: | :---: | :---: |
	| RDY | TGS OK | The TGS module has not detected an error; voltage and temperatures are within acceptable limits. |
	| ERR | TGS error | The TGS module has detected one or more errors. |
	
</div>


