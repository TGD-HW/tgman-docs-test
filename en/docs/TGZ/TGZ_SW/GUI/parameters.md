##Parameter settings
The settings of all parameters of the TGZ servo amplifier are available in the **Parameters** tab.
In addition to this detailed setting, it is also possible to find detailed information about the connected servo amplifier (type, serial number, etc.).

![TGZ GUI servo parameters](img/GUIparams.png){: style="width:100%;" }

The open window also consists of several panes:

- BASIC GROUPS - list of parameter groups (in individual groups it is possible to find and set all parameters of the servo amplifier).
- USER GROUPS - user groups (allow setting the display of selected parameter groups).
- DRIVE INFO - displays information about the given servo amplifier (type, serial number, HW version, firmware version, etc.).
- PARAMETERS - display and edit parameters of the active group
- MONITORED VALUES - AXIS 1 - displays basic status information (position, speed, proud, etc.) of Axis 1 of the TGZ servo amplifier, displays a code of possible errors and allows its reset.
- MONITORED VALUES - AXIS 2 - displays basic status information (position, speed, proud, etc.) of Axis 2 of the TGZ servo amplifier, displays a code of possible errors and allows its reset.

At the bottom of the window there is an informative status bar with several function buttons:

<div class="grid cards" markdown>

-   **COMMON**

    ---
	![Icon Common](../../../common/img/icoCommon.png){: style="width:50%;" }

- 	HW ENABLE status information the Disable function key allows the HW ENABLE to be switched off simultaneously on both axes of the servo amplifier

-   **AXIS 1**

    ---
	![Icon Ax1](../../../common/img/icoAx1.png){: style="width:85%;" }

-	- display of information about the status of axis 1 (error, warning message SW Enable)
    - the function key Disable enables switching off the SW ENABLE for axis 1
    - the function key Enable allows to switch on SW ENABLE for axis 1
    
-   **AXIS 2**

    ---
	![Icon Ax2](../../../common/img/icoAx2.png){: style="width:85%;" }

-	- display of information about the status of axis 2 (error, warning message SW Enable)
    - the function key Disable enables switching off the SW ENABLE for axis 2
    - the function key Enable allows to switch on SW ENABLE for axis 2
		
</div>

##Basic TGZ parameters in the TGZ GUI {#GUIbasicParams}
<table>
	<tr>
		<td colspan="10" bgcolor="#004F4F">Description of TGZ main parameters</td>
	</tr>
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
		<td bgcolor="#92D04F">Description [EN]</td>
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
		<td>Servo drive hw type 1/5</td>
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
		<td>Servo drive hw type 2/5</td>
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
		<td>Servo drive hw type 3/5</td>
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
		<td>Servo drive hw type 4/5</td>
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
		<td>Servo drive hw type 5/5</td>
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
		<td>HW version</td>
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
		<td>Firmware version</td>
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
		<td>Firmware build 1/5</td>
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
		<td>Firmware build 2/5</td>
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
		<td>Firmware build 3/5</td>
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
		<td>Firmware build 4/5</td>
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
		<td>Firmware build 5/5</td>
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
		<td>IP address X11 service UDP channel</td>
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
		<td>ID fieldbus</td>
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
		<td>Measured time between synchronization pulses<br>(only for DC functionality)</td>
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
		<td>Enable 1G speed fieldbus (preparing)</td>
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
		<td>Desired cycle time (used only without DC<br>functionality)</td>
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
		<td>Enable autostart of user program : 0 .. no autostart, 1 .. autostart from flash memory, (2 ..<br>autostart from SD .. preparing)</td>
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
		<td>Motor name 1 1/6</td>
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
		<td>Motor name 2 1/6</td>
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
		<td>Motor name 1 2/6</td>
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
		<td>Motor name 2 2/6</td>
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
		<td>Motor name 1 3/6</td>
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
		<td>Motor name 2 3/6</td>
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
		<td>Motor name 1 4/6</td>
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
		<td>Motor name 2 4/6</td>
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
		<td>Motor name 1 5/6</td>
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
		<td>Motor name 2 5/6</td>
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
		<td>Motor name 1 6/6</td>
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
		<td>Motor name 2 6/6</td>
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
		<td>Allowed stall rms current of motor 1</td>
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
		<td>Allowed stall rms current of motor 2</td>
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
		<td>Allowed peak current amplitude of motor 1<br>(Iamp = 1.41 * Irms)</td>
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
		<td>Allowed peak current amplitude of motor 2<br>(Iamp = 1.41 * Irms)</td>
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
		<td>Maximal mechanical speed of motor 1 - error<br>limit</td>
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
		<td>Maximal mechanical speed of motor 2 - error<br>limit</td>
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
		<td>Number of motor 1 polepairs (polepairs = poles<br>/ 2)</td>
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
		<td>Number of motor 2 polepairs (polepairs = poles<br>/ 2)</td>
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
		<td>Angle offset between zero of feedback encoder<br>and stator of motor 1</td>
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
		<td>Angle offset between zero of feedback encoder<br>and stator of motor 2</td>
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
		<td>Limit for overtemperature error - Minimal resistivity of motor 1 thermal sensor (used only for digital feedback with connected thermal<br>sensor)</td>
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
		<td>Limit for overtemperature error - Minimal resistivity of motor 2 thermal sensor (used only for digital feedback with connected thermal<br>sensor)</td>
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
		<td>Limit for overtemperature error - Maximal resistivity of motor 1 thermal sensor (used only for digital feedback with connected thermal<br>sensor)</td>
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
		<td>Limit for overtemperature error - Maximal resistivity of motor 2 thermal sensor (used only for digital feedback with connected thermal<br>sensor)</td>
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
		<td>Motor 1 static brake: 1 = yes , 0 = no</td>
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
		<td>Motor 2 static brake: 1 = yes , 0 = no</td>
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
		<td>ThermalTimeConstant of motor 1</td>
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
		<td>ThermalTimeConstant of motor 2</td>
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
		<td>Drive 1 name 1/3</td>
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
		<td>Drive 2 name 1/3</td>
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
		<td>Drive 1 name 2/3</td>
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
		<td>Drive 2 name 2/3</td>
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
		<td>Drive 1 name 3/3</td>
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
		<td>Drive 2 name 3/3</td>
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
		<td>Mode of drive 1 - see manual</td>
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
		<td>Mode of drive 2 - see manual</td>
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
		<td>Delay enable drive 1 after HW enable signal<br>rising edge X1</td>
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
		<td>Delay enable drive 2 after HW enable signal<br>rising edge X1</td>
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
		<td>Delay release brake of motor 1 after enable<br>drive</td>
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
		<td>Delay release brake of motor 2 after enable<br>drive</td>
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
		<td>Delay disable drive 1 after activating brake</td>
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
		<td>Delay disable drive 2 after activating brake</td>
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
		<td>Minimal DC link voltage - low voltage error level</td>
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
		<td>Maximal DC link voltage - high voltage error<br>level</td>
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
		<td>Current controller Q gain</td>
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
		<td>Current controller Q gain</td>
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
		<td>Current controller integral time</td>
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
		<td>Current controller integral time</td>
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
		<td>Current controller D relative gain to K</td>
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
		<td>Current controller D relative gain to K</td>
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
		<td>Time constant of current command filter (not<br>used)</td>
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
		<td>Time constant of current command filter (not<br>used)</td>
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
		<td>Percentable value of current command (100 =<br>100% goes via filter) (not used)</td>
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
		<td>Percentable value of current command (100 =<br>100% goes via filter) (not used)</td>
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
		<td>Current amplitude negative limit relatively to M- Inull (limiting output of speed controller)</td>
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
		<td>Current amplitude negative limit relatively to M- Inull (limiting output of speed controller)</td>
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
		<td>Current amplitude positive limit relatively to M- Inull (limiting output of speed controller)</td>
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
		<td>Current amplitude positive limit relatively to M- Inull (limiting output of speed controller)</td>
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
		<td>Negative voltage limit (output of current<br>controller)</td>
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
		<td>Negative voltage limit (output of current<br>controller)</td>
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
		<td>Positive voltage limit (output of current<br>controller)</td>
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
		<td>Positive voltage limit (output of current<br>controller)</td>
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
		<td>Cogging compensation factor 0 .. Off (Before<br>using function must be measured compensation data of motor)</td>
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
		<td>Cogging compensation factor 0 .. Off (Before using function must be measured compensation<br>data of motor)</td>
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
		<td>Velocity controller gain</td>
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
		<td>Velocity controller gain</td>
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
		<td>Velocity controller integral time</td>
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
		<td>Velocity controller integral time</td>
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
		<td>Velocity negative limit (limiting output of<br>position controller)</td>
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
		<td>Velocity negative limit (limiting output of<br>position controller)</td>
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
		<td>Velocity positive limit (limiting output of<br>position controller)</td>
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
		<td>Velocity positive limit (limiting output of<br>position controller)</td>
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
		<td>Time constant of velocity feedback lowpass filter<br>(not used)</td>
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
		<td>Time constant of velocity feedback lowpass filter<br>(not used)</td>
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
		<td>Time constant of velocity command lowpass<br>filter (not used)</td>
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
		<td>Time constant of velocity command lowpass<br>filter (not used)</td>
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
		<td>Velocity filter factor 0 .. not filtered (not used)</td>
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
		<td>Velocity filter factor 0 .. not filtered (not used)</td>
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
		<td>Position controller gain</td>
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
		<td>Position controller gain</td>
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
		<td>Speed feed forward</td>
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
		<td>Speed feed forward</td>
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
		<td>maximal position error - angle part</td>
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
		<td>maximal position error - angle part</td>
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
		<td>maximal position error - revolution part</td>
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
		<td>maximal position error - revolution part</td>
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
		<td>Feedback type : 1.. Hiperface DSL, 2.. Endat<br>, 4.. Incremental, 6.. BISS, 7.. SSI</td>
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
		<td>Feedback type : 1.. Hiperface DSL, 2.. Endat<br>, 4.. Incremental, 6.. BISS, 7.. SSI</td>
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
		<td>Feedback resolution per revolution(read only for<br>digital feedbacks type 1 and 2)</td>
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
		<td>Feedback resolution per revolution(read only for<br>digital feedbacks type 1 and 2)</td>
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
		<td>Incremental encoder feedback resolution</td>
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
		<td>Incremental encoder feedback resolution</td>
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
		<td>External incremental encoder resolution</td>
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
		<td>Number of resolver poles (not used - only for<br>optional board)</td>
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
		<td>Number of resolver poles (not used - only for<br>optional board)</td>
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
		<td>Command bits[1,0]=01 .. SW enable bit[3] = 1 ..<br>Clear errors</td>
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
		<td>Command bits[1,0]=01 .. SW enable bit[3] = 1 ..<br>Clear errors</td>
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
		<td>Required current (current mode = 1)</td>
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
		<td>Required current (current mode = 1)</td>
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
		<td>Required velocity (velocity mode = 2)</td>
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
		<td>Required velocity (velocity mode = 2)</td>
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
		<td>Required position - angle (position mode = 3)</td>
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
		<td>Required position - angle (position mode = 3)</td>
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
		<td>Required position - revolutions (position mode =<br>3)</td>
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
		<td>Required position - revolutions (position mode =<br>3)</td>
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
		<td>force outputs - set</td>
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
		<td>force outputs - set</td>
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
		<td>force outputs - clear</td>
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
		<td>force outputs - clear</td>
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
		<td>Main counter</td>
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
		<td>Actual current phase A</td>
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
		<td>Actual current phase A</td>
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
		<td>Actual current phase B</td>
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
		<td>Actual current phase B</td>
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
		<td>Actual current phase C</td>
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
		<td>Actual current phase C</td>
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
		<td>Actual current q</td>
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
		<td>Actual current q</td>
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
		<td>Actual current d</td>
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
		<td>Actual current d</td>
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
		<td>Actual position per revolution (resolution :<br>32bit per revolution)</td>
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
		<td>Actual position per revolution (resolution :<br>32bit per revolution)</td>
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
		<td>Actual number of revolutions</td>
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
		<td>Actual number of revolutions</td>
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
		<td>Actual motor speed</td>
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
		<td>Actual motor speed</td>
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
		<td>Actual speed error</td>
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
		<td>Actual speed error</td>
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
		<td>Actual angle error</td>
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
		<td>Actual angle error</td>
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
		<td>Actual revol error</td>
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
		<td>Actual revol error</td>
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
		<td>Status of drive : bit[0] = 1 .. Enabled, bit[1] = 1 .. HW Enable signal, bit[2] = 1 .. Software enable, bit[3] = 1 .. Brake released, bit [4] = 1 .. No error, bit[5] = 1 .. Initialization finished, bit[6] = 1<br>..fieldbus mode, .............</td>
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
		<td>Status of drive : bit[0] = 1 .. Enabled, bit[1] = 1 .. HW Enable signal, bit[2] = 1 .. Software enable, bit[3] = 1 .. Brake released, bit [4] = 1 .. No error, bit[5] = 1 .. Initialization finished, bit[6] = 1<br>..fieldbus mode, ..............</td>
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
		<td>Error of drive (see manual)</td>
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
		<td>Error of drive (see manual)</td>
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
		<td>Warning (not used)</td>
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
		<td>Warning (not used)</td>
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
		<td>Analogue input 1</td>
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
		<td>Analogue input 2</td>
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
		<td>DC-link voltage</td>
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
		<td>CPU temperature</td>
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
		<td>Desired position per revolution (fieldbus)</td>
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
		<td>Desired position per revolution (fieldbus)</td>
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
		<td>Desired number of revolutions (fieldbus)</td>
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
		<td>Desired number of revolutions (fieldbus)</td>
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
		<td>Fieldbus control register</td>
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
		<td>Fieldbus control register</td>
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
		<td>Fieldbus current setpoint</td>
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
		<td>Fieldbus current setpoint</td>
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
		<td>Fieldbus current limitation</td>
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
		<td>Fieldbus current limitation</td>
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
		<td>Digital inputs : bit[0] .. IN1,bit[1] .. IN3,bit[2] ..<br>IN5,bit[3] .. IN7</td>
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
		<td>Digital inputs : bit[0] .. IN2,bit[1] .. IN4,bit[2] ..<br>IN6,bit[3] .. IN8</td>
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
		<td>Rezistivity of motor temperature sensor (only for<br>digital feedback with connected temperature sensor)</td>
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
		<td>Rezistivity of motor temperature sensor (only for<br>digital feedback with connected temperature sensor)</td>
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
		<td>Required current (input - current controller)</td>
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
		<td>Required current (input - current controller)</td>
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
		<td>Current Ia rms value</td>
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
		<td>Current Ia rms value</td>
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
		<td>Current Ib rms value</td>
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
		<td>Current Ib rms value</td>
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
		<td>Current Ic rms value</td>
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
		<td>Current Ic rms value</td>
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
		<td>Integrated value I2t</td>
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
		<td>Integrated value I2t</td>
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
		<td>Required position per revolution (input -<br>position controller)</td>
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
		<td>Required position per revolution (input -<br>position controller)</td>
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
		<td>Required number of revolutions (input - position<br>controller)</td>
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
		<td>Required number of revolutions (input - position<br>controller)</td>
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
		<td>Required speed (input - speed controller)</td>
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
		<td>Required speed (input - speed controller)</td>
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
		<td>Status DSL fb encoder</td>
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
		<td>Status DSL fb encoder</td>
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
		<td>Digital outputs: bit[0] .. Out1, bit[1] .. Out3,<br>bit[2] .. Out5</td>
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
		<td>Digital outputs: bit[0] .. Out2, bit[1] .. Out4,<br>bit[2] .. Out6</td>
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
		<td>Measured time between packets for fieldbus<br>mode</td>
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
		<td>Desired acceleration of movement [ inc/s2 ] ..<br>see functional manual</td>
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
		<td>Desired acceleration of movement [ inc/s2 ] ..<br>see functional manual</td>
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
		<td>Desired deceleration of movenent [ inc/s2 ] ..<br>see functional manual</td>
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
		<td>Desired deceleration of movenent [ inc/s2 ] ..<br>see functional manual</td>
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
		<td>Actual position of movenent[ inc ] .. see<br>functional manual</td>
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
		<td>Actual position of movenent[ inc ] .. see<br>functional manual</td>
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
		<td>Actual position of movenent[ inc ] .. see<br>functional manual</td>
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
		<td>Actual position of movenent[ inc ] .. see<br>functional manual</td>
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
		<td>Destination position of movenent[ inc ] .. see<br>functional manual</td>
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
		<td>Destination position of movenent[ inc ] .. see<br>functional manual</td>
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
		<td>Destination position of movenent[ inc ] .. see<br>functional manual</td>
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
		<td>Destination position of movenent[ inc ] .. see<br>functional manual</td>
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
		<td>Actual speed of movenent[ inc/s ] .. see<br>functional manual</td>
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
		<td>Actual speed of movenent[ inc/s ] .. see<br>functional manual</td>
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
		<td>Desired speed of movenent in position mode[<br>inc/s ] .. see functional manual</td>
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
		<td>Desired speed of movenent in position mode[<br>inc/s ] .. see functional manual</td>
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
		<td>Desired speed of movenent in speed mode[<br>inc/s ] .. see functional manual</td>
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
		<td>Desired speed of movenent in speed mode[<br>inc/s ] .. see functional manual</td>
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
		<td>Mode of profile generator 0 = speed mode, 1 = position mode, 2( only read ) = signalizing deceleration ramp in position mode .. see<br>functional manual</td>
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
		<td>Mode of profile generator 0 = speed mode, 1 = position mode, 2( only read ) = signalizing deceleration ramp in position mode .. see<br>functional manual</td>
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
		<td>Flag end of movement 1 = Destination position is reached .. see functional manual</td>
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
		<td>Flag end of movement 1 = Destination position is reached .. see functional manual</td>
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
		<td>Type of speed profile 0 = harmonic non symetric, 1 = harmonic symetric, 2 = full harmonic, 3 = trapezoidal .. see functional<br>manual</td>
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
		<td>Type of speed profile 0 = harmonic non symetric, 1 = harmonic symetric, 2 = full harmonic, 3 = trapezoidal .. see functional<br>manual</td>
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
		<td>Number of bit per revolution for internal pg calculation. It affects the resolution of speeds and accelerations (decelerations) .. see<br>functional manual</td>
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
		<td>Number of bit per revolution for internal pg calculation. It affects the resolution of speeds and accelerations (decelerations) .. see<br>functional manual</td>
	</tr>
</table>
