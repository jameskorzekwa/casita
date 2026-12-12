# Mopeka propane sensors — installed 2026-12-11

**Current hardware:** two Mopeka Pro Check Universal sensors (HA reports
model M1017), one under each 20 lb propane cylinder. They replace both DYP L06
sensors and the propane ESPHome integration. The separate grey-tank Mopeka is
unchanged and remains diagnostic only.

**Scope agreed with the owner:** replace the sensors everywhere now; investigate
the percentage mismatch and physically calibrate later. Live raw readings and
the software migration are verified. Accurate propane mass/percentage is **not**
verified.

## Identity and source entities

The owner corrected a physical sensor swap during installation. HA's two device
names and all eight enabled native entity IDs were then swapped to match the
physical cylinders and app:

| Physical cylinder | HA device | Native liquid-height entity |
| --- | --- | --- |
| Tank 1, already used since filling | Propane Tank 1 | `sensor.outside_propane_tank_1_tank_level` |
| Tank 2, not used since filling | Propane Tank 2 | `sensor.outside_propane_tank_2_tank_level` |

Both devices are in **Outside**, use the built-in **Mopeka** integration over
Bluetooth, and have medium **propane**. Each also exposes
`sensor.outside_propane_tank_N_reading_quality`, `_temperature`, and `_battery`.
Raw heights are displayed in inches; they are not percentages. Both sensors
reported 100% reading quality and 100% battery during migration.

No re-pairing, firmware install, or HA restart was needed.

## Stable consumer IDs, new sources

Four **UI template helpers attached to the corresponding Mopeka devices** now
own the old public entity IDs. These are compatibility IDs, **not** readings from
the retired ESP32:

| Entity ID | New source / purpose |
| --- | --- |
| `sensor.casita_tank_monitor_propane_1` | Tank 1 Mopeka height → estimated percentage |
| `sensor.casita_tank_monitor_propane_1_remaining` | Tank 1 estimated percentage × 20 lb |
| `sensor.casita_tank_monitor_propane_2` | Tank 2 Mopeka height → estimated percentage |
| `sensor.casita_tank_monitor_propane_2_remaining` | Tank 2 estimated percentage × 20 lb |

Keeping this contract avoids reflashing the e-ink display and changing every
consumer's ID. The four original ESPHome registry entries were renamed to
`sensor.retired_dyp_propane_N` / `_remaining`, disabled and unshared. The entire
old **Casita Tank Monitor** ESPHome config entry is disabled (not deleted), so it
cannot reclaim the IDs or publish old readings. Its other shared labels were
removed. The old firmware/source is retained as historical build material, not
an active propane source.

### Estimation, not calibration

The provisional conversion uses the published ESPHome `20LB_V` reference:
**38 mm empty, 254 mm full**. This is a generic reference, **not a measured
calibration for these cylinders**:

```text
estimated percent = clamp((height_mm - 38) / (254 - 38) × 100, 0, 100)
estimated pounds  = estimated percent × 20 / 100
```

The helpers normalize mm, cm, m, inches or feet using the source entity's
actual unit; an unsupported unit makes the helper unavailable. A missing,
non-numeric or negative height, missing quality, or quality below 66% also makes
it unavailable rather than inventing a zero. A real zero height with valid
quality remains zero. Pounds inherit the guarded percentage's availability.

Helper names and dashboard percentage labels say **estimate**. The deployed
e-ink firmware retains its existing numeric labels; this document records their
estimate status without an otherwise unnecessary reflash.

At one verification sample the raw heights were about 9.76 in and 10.71 in,
giving approximately **97% and 100%** with this reference. The owner saw about
**65% and 71%** in the Mopeka app with **20 lb vertical** selected. **That
disagreement remains unresolved by explicit owner choice.** The app percentages
were not used to reverse-engineer an unsupported profile, and neither sensor
was forced to full based on the expectation of an unused cylinder.

At a future known refill, or by gross cylinder weight minus stamped tare weight,
check the profile and both physical readings. Do not use the retired DYP
**Mark Full** buttons; they no longer apply. Temperature can change liquid
volume without changing its mass. The gauges are not leak detectors or filling
safety controls.

References:

- [HA Mopeka integration: medium and Bluetooth](https://www.home-assistant.io/integrations/mopeka/)
- [ESPHome standard-cylinder reference](https://github.com/esphome/esphome/blob/dev/esphome/components/mopeka_pro_check/sensor.py)

## Consumers migrated

- **Casita Status** overview: the same four IDs now resolve to Mopeka-backed
  helpers; percentage labels explicitly say estimate.
- **Casita Status → Maintenance:** replaced the DYP echo/filter/sample controls,
  full-level numbers and **Read now / Mark full** buttons with Mopeka raw height,
  reading quality, temperature and battery. Removed the retired monitor's
  Wi-Fi/uptime/IP rows.
- **Home HA → Casita RV:** the same changes, using the `rv_` mirrors.
- **Home HA → Testing Areas:** removed the obsolete DYP full-level controls.
- **Home mirror:** the two new Mopeka devices and four helpers have the `shared`
  label. The existing shared-label service selected their enabled entities,
  and all eight native diagnostics plus four estimated values were read back at
  home. The 29 obsolete mirrored entities were disabled/hidden, preserving
  their historical records rather than exposing dead controls.
- **E-ink:** the deployed configuration subscribes to these same four stable
  IDs; demo mode is off, the device is connected, and **Refresh display** was
  sent successfully. No firmware change was needed. Its Device Builder comment
  now identifies the Mopeka-backed contract. Physical pixels were not inspected.
- **Automations/scripts/templates:** live configuration inspection found no
  additional propane consumers needing rewriting. The 12 Casita UI template
  helpers were checked; only the four new helpers reference propane. YAML
  searches on both hosts found only the e-ink consumer and retired ESPHome
  source on Casita, and no matching home YAML.

## Reproducible configuration and tests

[`home-assistant/mopeka_helpers.py`](home-assistant/mopeka_helpers.py) emits the
four UI helper flow definitions as JSON, without host addresses, device IDs or
credentials. During installation each definition was submitted through HA's
template config flow, attached to its matching Mopeka device, assigned the
compatibility ID and `shared` label. These are **UI helpers**, not an additional
YAML package: do not install a second copy.

[`home-assistant/mopeka_dashboards.py`](home-assistant/mopeka_dashboards.py)
transforms dashboard JSON (`--home` uses `rv_` entities); it does not access HA.
Dashboard writes used fresh equality checks against saved pre-change snapshots,
followed by full readback verification.

```sh
python3 -m unittest discover \
  -s modifications/07-tank-monitor/home-assistant -v
```

Tests cover both tank mappings, compatibility IDs, supported length units,
clamping, missing/invalid states, poor reading quality, pounds availability,
dashboard diagnostic replacement and preservation of unrelated cards.

Seven live snapshots over 60 seconds on 2026-12-11 matched each raw height to
its helper calculation and home mirror; both qualities stayed at 100%.
Dashboard JSON was read back exactly after each save.
All three Casita and nine home dashboards were scanned afterward: no references
to retired propane diagnostics/controls remained. All 12 propane references on
each host resolved to live states. The four saved helper definitions matched
the source; 16 additional availability/unit-conversion cases passed in HA's own
template renderer without changing real sensor states. Mopeka/template error
queries were empty. The updated e-ink YAML was byte-identical to its live Device
Builder file; only its explanatory comments changed.

### Rollback

Keep the retired ESPHome entry disabled unless intentionally restoring the old
hardware. To roll back, first remove/rename the four replacement helpers so the
IDs are free; restore the four original registry names, re-enable the old entry,
restore the intended `shared` labels, then restore saved dashboard configurations.
Do not enable both providers under the same IDs. Registry/dashboard snapshots
and live verification evidence were retained privately on the execution host;
no credential-bearing HA stores were copied or edited.
