##3D view
![3D view IO side](img/IOside.webp){: style="width:80%;" }
<br>
<br>
![3D view FB side](img/MotSide.webp){: style="width:65%;" }

##Connectors
___
### EtherNET/EtherCAT side view
___

![TGZ-S-48-100/250 ENET/ECAT side](../../common/img/TGZ-S-48-100_250_enetCon.png){: style="width:60%;" }

___
### View of the CAN/IO/SD Side
___

![IO/CAN/SD connectors](../../common/img/TGZ-S-48-100_250_IO.png){: style="width:60%;" }

<div class="grid cards" markdown>

-   **X1 - Control supply voltage**

    ---
	
	PCB connector top view:
	
	![Molex Micro-Fit 3.0 436450500](../../common/img/436500518.webp){: style="width:90%;" }
	
	Counterpart PCB side view:
	
	![Molex Micro-Fit 3.0 436450500 w wires](../../common/img/436450500_1.webp){: style="width:90%;" }
	
	Counterpart wire side view:
	
	![Molex Micro-Fit 3.0 436450500 w wires back](../../common/img/436450500_2.webp){: style="width:90%;" }	

-    Molex Micro-Fit 3.0 - 436450500

	---

	--8<-- "common/X1_24V_5pin_Microfit.md"
	
	!!! warning "Warning"
		
		Pin 2 of connector X1 - "+24 VDC output" must be connected externally to pin 2 of connector P7 (power supply for static brake diagnostics).
		
		Note the orientation of the connector - locking lever on top = pin 1 on the right. Locking lever faces outside the PCB.
		
	!!! info "Connector crimps"
	
		Match the type of crimps to the selected wire cross section.

-   **X8 - Digital I/O, analog inputs**

    ---
	Cable side view   
	
	![X8 pinout](../../common/img/1277370000.svg){: style="width:100%;" }
	3D view - cable side   
	
	![X8 pinout 3D](../../common/img/1277370000_1.svg){: style="width:100%;" }
	Front view (TGZ side)   
	
	![X8 pinout front](../../common/img/1277370000_2.svg){: style="width:100%;" }

	Please see details about
	[digital inputs DI1-8](../../common/commonHW_DI.md#commonDI1-8), 
	[digital outputs DO1-6](../../common/commonHW_DO.md#commonDO1-6) and
	[analog inputs AI1-2](../../common/commonHW_AI.md#commonAI1-2) 
	in the [Common hardware section](../../common/commonHW_DI.md#commonDI1-8).
	

-    Weidmüller B2CF 3.50/22/180 SN OR BX

	---

	--8<-- "common/X8_IO_22pin_B2CF.md"
	
	!!! warning "Warning"	
	
		For proper operation of the DI(1-6) it is necessary to supply at least one of the VCC DO (pin 11 and 12).
		Inputs DI7,8 are independent of the DO VCC supply voltage and work correctly even without it.
	
-   **X9 - MicroSD card**

    ---
![uSD card connector](../../common/img/uSD.png){: style="width:60%;" }

-    Use a standard microSD card. The card is included with the TGZ servo amplifier. For more information, see [SD cards](../TGZ_SW/SD/SD.md#SDparams).

-   **X10 - CAN**

    ---
	Cable side view   
	![CAN connector](../../common/img/1277270000.svg){: style="width:25%;" }
	
	3D view - cable side   
	![CAN connector](../../common/img/1277270000_1.svg){: style="width:45%;" }
	
	Front view (TGZ side)   
	![CAN connector](../../common/img/1277270000_2.svg){: style="width:35%;" }

-    Weidmüller B2CF 3.50/04/180 SN OR BX

    ---

	--8<-- "common/X10_CAN_4pin_B2CF.md"
	
	For more information on the HW version of the CAN bus, see [CAN bus](../../common/commonHW_CAN.md#commonCAN).
	
-	**LED display**

	---
	
	![LED display](../../common/img/TGZ_LED.png){: style="width:60%;" }
	
-	LED display indicates the status of the servoamplifier. See [TGZ status indicators](../TGZ_SW/LED/description.md#LED_sigs) for detailed description.

-	**status LEDs**

	---
	
	![status LEDs](../../common/img/statusLedsECAT.svg){: style="width:100%;" }
	
-	LED diodes

	---
	
	--8<-- "common/LEDsigAx12.md"
	
	A complete description of the meaning of the status LEDs can be found here: [TGZ status indicators](../TGZ_SW/LED/description.md#LED_sigs)

</div>

   
___
### Feedback side view
___

![Motor/Feedback connectors](../../common/img/TGZ-S-48-100_250_FBconns.png){: style="width:60%;" }

<div class="grid cards" markdown>

-   **X5 - External encoder (FBE)**

    ---
	Cable side view 	
	![FBE connector](../../common/img/1277320000.svg){: style="width:60%;" }
	
	3D view - cable side   
	![FBE connector](../../common/img/1277320000_1.svg){: style="width:60%;" }
	
	Front view (TGZ side)   
	![FBE connector](../../common/img/1277320000_2.svg){: style="width:60%;" }	

-    Weidmüller B2CF 3.50/12/180 SN OR BX

	---

	--8<-- "common/X5_FBE_12pin_B2CF.md"
	
	For more information on external feedback, see [FBE Feedback](../../common/commonHW_FBE.md#commonFBE).

-   **X6 - Feedback axis 1**

    ---
	
	Cable side view 	
	![FB1 connector](../../common/img/1277290000.svg){: style="width:50%;" }
	
	3D view - cable side   
	![FB1 connector](../../common/img/1277290000_1.svg){: style="width:50%;" }
	
	Front view (TGZ side)   
	![FB1 connector](../../common/img/1277290000_2.svg){: style="width:50%;" }

-    Weidmüller B2CF 3.50/08/180 SN OR BX

    ---

	--8<-- "common/X6_FB1_8pin_B2CF.md"
	
	For more information regarding Feedback 1, please see [Feedback FB1, FB2](../../common/commonHW_FB12.md#commonFB12).
	
-   **X7 - Feedback axis 2**

    ---
	
	Cable side view 	
	![FB2 connector](../../common/img/1277290000.svg){: style="width:50%;" }
	
	3D view - cable side   
	![FB2 connector](../../common/img/1277290000_1.svg){: style="width:50%;" }
	
	Front view (TGZ side)   
	![FB2 connector](../../common/img/1277290000_2.svg){: style="width:50%;" }

-    Weidmüller B2CF 3.50/08/180 SN OR BX

    ---

	--8<-- "common/X7_FB2_8pin_B2CF.md"
	
	For more information regarding Feedback 2, please see [Feedback FB1, FB2](../../common/commonHW_FB12.md#commonFB12).
	
</div>
___
### PCB view
___

![PCB connections](../../common/img/TGZ-S-48-100_250RI_brd.webp){: style="width:70%;" }

!!! warning "Regenerative braking"

	In cases when the drive is not powered by a battery (e.g., a Li-ion battery pack), 
	it is necessary for machines with greater kinetic energy to ensure its dissipation, for example, in a resistive element using a chopper unit.

<div class="grid cards" markdown>

-   **P7 - Static brake**

    ---
	
	PCB connector top view:
	
	![Brake connector](../../common/img/430450412.webp){: style="width:60%;" }
	
	Counterpart PCB side view:
	
	![Molex Micro-Fit 3.0 2147551041 w wires](../../common/img/2147551041_1.webp){: style="width:60%;" }
	
	Counterpart wire side view:
	
	![Molex Micro-Fit 3.0 436450500 w wires cable side](../../common/img/430250400.webp){: style="width:60%;" }

-    Molex Micro-Fit 3.0 - 430250400

	---

	--8<-- "common/P7_BR_4pin_Microfit.md"
	
	!!! info "Connector crimps"
	
		Match the type of crimps to the selected wire cross section.
		
	!!! info "Holding motor brake"

		For additional information on using the motor brake with the TGZ servo drive, see the [Standard Brake](../../common/commonHW_StandardBrake.md#StandardBrakeDesc) section.		
		
-   **P8 - Static brake - additional connector**

    ---
	
	![Brake connector aux](../../common/img/430450412.svg){: style="width:60%;" }

-    Molex Micro-Fit 3.0 - 430250400

	---

	--8<-- "common/P8_BR_4pin_Microfit.md"
	
	!!! note "P8 connector"
	
		This connector does not connect for standard use of the single axis servo amplifier.
	
	!!! info "Connector crimps"
	
		Match the type of crimps to the selected wire cross section.
		
-   **P3 - External temperature sensor PT1000**

    ---
	
	PCB connector top view:
	
	![External thermistor](../../common/img/436500215.webp){: style="width:60%;" }
	
	Counterpart PCB side view:
	
	![External thermistor counterpart PCB](../../common/img/436450200_1.webp){: style="width:60%;" }
	
	Counterpart wire side view:

	![External thermistor counterpart wires](../../common/img/436450200_2.webp){: style="width:60%;" }

-    Molex Micro-Fit 3.0 - 436500215

	---

	--8<-- "common/P3_Term_2pin_Microfit.md"
	
	!!! note "Polarity"
	
		The PT1000 temperature sensor does not have a specified polarity.
	
	!!! info "Connector crimps"
	
		Match the type of crimps to the selected wire cross section.		

</div>