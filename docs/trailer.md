# Trailer Specifications and Equipment

What is installed on the trailer, with the source of each fact. "To confirm" means the value is believed correct but has not been read off the equipment label. Update this file whenever a label is read or equipment changes.

## Trailer

| Item | Value | Source / status |
| --- | --- | --- |
| Model | 2026 Casita Liberty 17 Deluxe | Owner |
| Options | Factory Solar System Package (300 Ah LiFePO4, 2000 W inverter with two inverted outlets, 200 W portable solar panel) | Casita add-ons page |
| GVWR | 3,500 lb | Casita / dealer listings |
| Dry weight | About 2,480 lb (17' Deluxe) | Dealer listings; weigh the actual trailer |
| Dry tongue weight | Not published; owners report 350-450 lb loaded | To measure |
| Length / width | 204 in (17 ft) / 80 in | Dealer listings |
| Track width / hitch to axle | Not measured (center of tire tread to center of tire tread; coupler center to axle center line) | To measure; needed by the level sensor, [mod 13](../modifications/13-rv-level-sensor/README.md#step-6-measure-the-trailer-geometry) |
| Fresh water | 25 gal, tank 12 in tall (natural polyethylene, inside, rear passenger side bay) | Owner, 2026-10-28, confirming the owner's manual ("the Casitas come with a 16 gallon fresh water tank; only the 17' has the option of a 25 gallon tank"); this trailer has the 25 gal option. Supersedes the 23 gal recorded 2026-10-27 (an error) and matches the 25 gal recorded 2026-10-21. Height measured by owner 2026-10. Confirm capacity with a measured fill during the [mod 07](../modifications/07-tank-monitor/water-tanks.md#calibrate) calibration |
| Grey water | 32 gal, belly tank under the floor, **3.75 in tall outside** (about 85 mm inside), black polyethylene, not enclosed or insulated | Owner, 2026-10-21, and Casita store (32 gal); height measured by the owner 2026-10-28. The only tank exposed to outside air; see [mod 12](../modifications/12-cold-weather/README.md) |
| Black water | 15 gal, inside, under the toilet; 3 in ABS drain to the termination valve under the trailer | Owner manual; location confirmed by owner 2026-10-21 |
| Tank monitor | None from the factory; [mod 07](../modifications/07-tank-monitor/README.md): two Mopeka Pro Check Universal propane sensors replaced DYP/ESPHome on 2026-12-11 (percentage calibration deferred); Garnet SeeLeveL Soul reads fresh and grey senders, with a separate grey Mopeka diagnostic | Owner reports; live HA migration verified |
| Propane | 2 x 20 lb tanks | Level monitor: [mod 07](../modifications/07-tank-monitor/README.md) (device installed 2026-10-27, sensors being seated) |
| Microwave | None | Owner |

## Tow Vehicle

| Item | Value |
| --- | --- |
| Vehicle | 2026 Toyota RAV4 PHEV |
| Tow rating | 3,500 lb (equal to the trailer's GVWR, so there is no margin) |
| Hitch | 750 lb tongue weight limit, 5,000 lb towing |

Keep loaded tongue weight at 10-15% of the actual trailer weight (about 300-450 lb). See the weight section of the [upgrade plan](off-grid-upgrade-plan.md).

## Electrical

| Component | Model | Notes |
| --- | --- | --- |
| Batteries | 2 x Renogy Core Mini 12.8 V 300 Ah LiFePO4 w/ low-temperature protection (RBT12300LFP-M) | One factory, one added ([mod 01](../modifications/01-second-battery/README.md)), both in the rear center battery compartment. 200 A BMS, 150 A max charge, M8 terminals at 8 N-m, no self-heating (charging stops below 32 F), no Bluetooth |
| Battery fusing and distribution | 200 A MEGA fuse on each battery; Joinfworld 250 A positive and negative busbars; 1/0 AWG copper-clad aluminum cable | No battery disconnect switch. Upgrades recommended in [mod 01](../modifications/01-second-battery/README.md#recommended-follow-ups) |
| Inverter | Xantrex Freedom X 2000, 12 V, 120 V (817-2000), with the Freedom X Bluetooth Remote Panel (808-0817-02) | Installed October 2026 ([mod 11](../modifications/11-xantrex-freedom-x-inverter/README.md)), replacing the factory Renogy 2000 W (RNG-INVT-2000-12V-P2; 4000 W surge, 166.6 A max DC). Freedom X: 2000 W continuous, 4000 W 5 s surge, 192 A DC at full load, built-in 30 A transfer relay, 85-140 V AC input. Wiring to the TS-30 and the DC fuse to document |
| Transfer switch | Go Power GP-TS-30 | Shore on the GENERATOR (dominant) leads, inverter on the SHORE/Power Cord leads, output to the WFCO main ([mod 03](../modifications/03-whole-panel-inverter/README.md)) |
| Shore-only breaker box | SYIZYEN HT-5 DIN enclosure: 30 A US Breaker C60X1C30 (to TS-30), 2 x 20 A CHTAIXI C20 (converter, water heater element) | Next to the WFCO under the seat by the sink |
| Former inverted outlets | 2 outlets, factory-wired from the inverter's hardwire terminal | Now on the WFCO's former water heater 20 A breaker (12 AWG), so they work on shore and inverter |
| Power center | WFCO WF-8900-AD series (auto-detect lithium/lead-acid), 55 A converter | Exact model (for example WF-8955-AD) to confirm |
| DC rocker panel | Nilight logo visible; exact model unknown | Owner confirmed DC rockers, 2026-10-13. Photo description: four illuminated rocker switches and digital readout apparently 13.5 V. Cutout, rear pinout, load identities, currents, and fuse sizes unknown. [Mod 06](../modifications/06-smart-dc-switches/README.md): four BANDC momentary rockers and a Waveshare ESP32-S3-POE-ETH-8DI-8RO in the adjacent cabinet, installed 2026-10-23; two switches run the LED light circuits, two are spares; voltmeter retained |
| WFCO breakers | 30 A main (fed from the TS-30) and five 20 A branches | The former converter breaker now feeds only the sink and door outlets; the former water heater breaker feeds the former inverted outlets. A/C breaker size to confirm |
| Shore power | 30 A, 25 ft 10-gauge cord | Casita FAQ |
| Solar | 200 W portable suitcase panel with its own controller | Factory. Set the controller to lithium |
| Battery monitor | Renogy 500 A Battery Monitor with Shunt (RBM500); display board Baiway TF03H V35 | Batteries on shunt B-; every load and charger (including the converter and Starlink) on P-. Shunt confirmed 500 A / 75 mV (0.00015 ohm) on 2026-10-14; see [mod 04](../modifications/04-battery-monitor-esp32/README.md) |
| Starlink | Starlink Mini on 12 V via RVMARINEPAT 12-36 V adapter; Casita factory exterior Starlink port | [mod 05](../modifications/05-starlink-12v-power/README.md). Needs a 10 A inline fuse added |
| Trailer network | GL.iNet Slate 7 (GL-BE3600) travel router; Home Assistant OS on a Raspberry Pi 4 Model B on the trailer network, with the ESPHome Device Builder, Tailscale, Matter Server and OpenThread Border Router add-ons and a Home Assistant Connect ZBT-1 (Thread) | Hosts the battery monitor ([mod 04](../modifications/04-battery-monitor-esp32/README.md)). Reachable remotely over Tailscale only. Its entities are mirrored to the home Home Assistant (Remote Home-Assistant integration) |
| Home Assistant monitor | `casita-battery-monitor`: Seeed XIAO ESP32-S3 in the RBM500 housing, with a GODIYMODULES INA228 module (B0GX5HM4X3) reading the RBM500 shunt | ESPHome device in the trailer's Home Assistant, running since 2026-10-13 with plausible readings; shunt calibration to confirm; see [mod 04](../modifications/04-battery-monitor-esp32/README.md) |
| E-ink dashboard | Seeed/TRMNL 7.5" (OG) DIY Kit: XIAO ESP32-S3 Plus driver board, 800 x 480 e-paper | Ordered, not built; ESPHome device `casita-dashboard` on the trailer's Home Assistant; see [mod 08](../modifications/08-eink-dashboard/README.md) |
| AC meter | Shelly EM Gen3 on the TS-30 PANEL output, second clamp on the shore cord | Planned, not purchased; see [mod 10](../modifications/10-ac-power-meter/README.md) |
| Level sensor | LSM6DS3 accelerometer breakout (Amazon B0FKT9ZR2X) on a XIAO ESP32-S3, ESPHome device `casita-level` | Designed, parts on hand, not built; see [mod 13](../modifications/13-rv-level-sensor/README.md) |

## Heating, Cooling and Appliances

| Component | Model | Notes |
| --- | --- | --- |
| Air conditioner | Coleman-Mach Mach 8 Plus Cub, 37200 series (R-32), 9,200 BTU | Likely 37201-076. Wiring sticker 1976-764 (PP 03-20): compressor Run = white, Common = black, Start = red. About 9.3-9.9 A cooling. SpartanStart soft start installed; factory start capacitor and PTCR removed ([mod 02](../modifications/02-ac-soft-start/README.md)) |
| Thermostat | Airxcel | [Manual](../manuals/air-conditioning/airxcel-thermostat-manual.pdf) |
| Refrigerator | 12 V only (compressor) | Model to record |
| Water heater | Gas/electric; expected 6 US gal (22.7 L), label to confirm | Electric element now on the shore-only box (works only on shore power). Model, capacity and element rating to confirm from the installed label; see [capacity and electric heat-up](#water-heater-capacity-and-electric-heat-up) |
| Furnace | Propane | Model to record; [manual from Casita](../manuals/appliances/furnace-manual.pdf) |
| Range/cooktop | Suburban SRNA3 (per Casita's manual list) | To confirm |
| Water pump | Shurflo/Flojet (per Casita's manual list) | To confirm |
| Roof vent fan | MaxxAir MaxxFan Deluxe (per Casita's manual list) | To confirm |
| TV | Insignia Fire TV; exact model to confirm | Owner confirmed 2026-10-31; supersedes the NTD-2256 assumption from Casita's manual list. ADB volume read/set verified; [fan-volume automation](ha-tv-fan-volume.md) installed |
| Awning | Fiamma F45s (per Casita's manual list) | To confirm |
| Axle | Dexter (per Casita's manual list) | To confirm |
| LP/CO detector | Safe-T-Alert 30 series (per Casita's manual list) | To confirm |

Items marked "per Casita's manual list" come from the manuals Casita publishes for its trailers, not from this trailer's labels.

## Water Heater Capacity and Electric Heat-Up

Researched 2026-10-31: **expected tank capacity is 6 US gallons (22.7 L)**, separate from the 25 gal fresh-water tank. This is not yet confirmed from this trailer's equipment label. [Casita's manual index](https://casitatraveltrailers.com/user-manuals/) links a [Dometic 6-gallon gas/electric manual](https://epi.dometic.com/externalassets/dometic-water-heater-6-gallon-gas-electric_9600024379_81175.pdf), as well as the [Suburban direct-vent manual](../manuals/appliances/direct-vent-gas-water-heater-manual.md). A generic manual listing does not establish which model is installed; record the heater's model, capacity and element wattage when its label is checked.

**Electric-only planning estimate: about 50-60 minutes from 60 F to 140 F**, assuming a full 6 US gal tank, a roughly 1.4 kW element at its rated supply voltage, no hot-water draw and no propane heating. Starting at 40 F takes over an hour to reach 140 F. The archived Suburban manual's searchable text specifies a 1,440 W, 120 V element (Figure 6); that rating is a reference for the estimate, **not a confirmed rating of this trailer's heater**.

| Starting water temperature | Target water temperature | Ideal heat-up at 1,440 W |
| --- | --- | --- |
| 60 F | 120 F | 37 minutes |
| 60 F | 140 F | 49 minutes |
| 40 F | 140 F | 61 minutes |

Calculated using `time = mass × specific heat × temperature rise / power`, with 22.7 kg of water and specific heat 4.186 kJ/(kg·C). These are ideal water-only estimates, not measured recovery times: heating the tank itself, heat loss, lower supply voltage and water use increase the time. Targets are calculation examples, not confirmed thermostat settings or recommended tap temperatures; 140 F water can scald. Confirm the installed heater's rating and thermostat specification, then time an actual cold-start cycle to refine the estimate.

The electric element is on the **shore-only breaker box**, so it does not heat from the batteries/inverter in the current wiring. Always fill and purge air from the water heater before energizing the element; never run it dry.

### Propane and Combined Heating from 40 F

For a **6 gal Suburban-style gas/electric heater**, budget roughly **40-45 minutes on propane alone** or **25-30 minutes on propane plus electric** to heat water from **40 F to 140 F**, with no water draw. These are conditional planning estimates, not measurements of the installed heater.

[Suburban's 6 gal product specifications](https://suburbanrv.com/water-heating/tank-water-heaters/advantage-water-heaters/6-gallon-tank/) list a 12,000 BTU/h burner, 1,440 W optional element, and recovery rates of 10.1 gal/h gas and 6.1 gal/h electric. Assuming those recovery rates use a 90 F temperature rise (the webpage does not state the rating's temperature rise), scaling to a 100 F rise gives `6 / 10.1 × 60 × 100 / 90 = 39.6 minutes` on gas and `6 / (10.1 + 6.1) × 60 × 100 / 90 = 24.7 minutes` combined. Confirm the rating basis and installed model before treating these as model-specific performance figures.

**Simultaneous operation:** [Suburban's FAQ](https://suburbanrv.com/service-support/faqs/) explicitly permits operating its gas/electric water heater's burner and factory electric element together for faster recovery. Confirm this trailer's model and its instructions before applying that guidance to the installed unit. Both modes require a full water heater; combined operation also requires shore power in this trailer. At the reference rating, the element alone draws 12 A at 120 V, so account for other loads on the 30 A shore supply. The 140 F calculation target is not a safe bathing temperature; mix with cold water to avoid scalding.

## Battery Bank Energy

- 600 Ah x 12.8 V = about 7.7 kWh nominal; about 510 Ah usable at 85%.
- The fridge draws from the batteries all the time off-grid: budget about 25-50 Ah per day, more in hot weather.
- The inverter draws about 1.5-2 A just being on.
