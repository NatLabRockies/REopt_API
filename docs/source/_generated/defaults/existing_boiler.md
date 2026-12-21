<!-- GENERATED REFERENCE: DO NOT EDIT -->

**API declarations.** A model declaration can differ from API validation or standalone Julia. Where units are marked unknown, they have not been verified. Effective API and standalone Julia are shown separately.

```{list-table}
:header-rows: 1

* - Field
  - Django type
  - Units
  - Description
  - Declared default
  - Declared bounds
  - Effective API default
  - Standalone Julia
  - Source
* - ExistingBoiler.can&#95;serve&#95;dhw
  - BooleanField
  - unitless
  - Boolean indicator if the existing boiler can serve domestic hot water load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;ExistingBoilerInputs.can&#95;serve&#95;dhw
* - ExistingBoiler.can&#95;serve&#95;process&#95;heat
  - BooleanField
  - unitless
  - Boolean indicator if the existing boiler can serve process heat load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;ExistingBoilerInputs.can&#95;serve&#95;process&#95;heat
* - ExistingBoiler.can&#95;serve&#95;space&#95;heating
  - BooleanField
  - unitless
  - Boolean indicator if the existing boiler can serve space heating load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;ExistingBoilerInputs.can&#95;serve&#95;space&#95;heating
* - ExistingBoiler.can&#95;supply&#95;steam&#95;turbine
  - BooleanField
  - unitless
  - If the boiler can supply steam to the steam turbine for electric production
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;ExistingBoilerInputs.can&#95;supply&#95;steam&#95;turbine
* - ExistingBoiler.efficiency
  - FloatField
  - unknown
  - Existing boiler system efficiency &#45; conversion of fuel to usable heating thermal energy.
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - ExistingBoiler.production&#95;type = "hot&#95;water"&#58; 0.8; ExistingBoiler.production&#95;type = "steam"&#58; 0.75
  - ExistingBoiler.production&#95;type = "hot&#95;water"&#58; 0.8; ExistingBoiler.production&#95;type = "steam"&#58; 0.75
  - reoptjl/models.py&#58;ExistingBoilerInputs.efficiency
* - ExistingBoiler.emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of CO2e emitted per MMBTU of fuel burned.
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;ExistingBoiler.fuel&#95;type&#41;
  - Calculated by REopt.ExistingBoiler
  - reoptjl/models.py&#58;ExistingBoilerInputs.emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;mmbtu
* - ExistingBoiler.emissions&#95;factor&#95;lb&#95;NOx&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of NOx emitted per MMBTU of fuel burned.
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;ExistingBoiler.fuel&#95;type&#41;
  - Calculated by REopt.ExistingBoiler
  - reoptjl/models.py&#58;ExistingBoilerInputs.emissions&#95;factor&#95;lb&#95;NOx&#95;per&#95;mmbtu
* - ExistingBoiler.emissions&#95;factor&#95;lb&#95;PM25&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of PM2.5 emitted per MMBTU fuel burned.
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;ExistingBoiler.fuel&#95;type&#41;
  - Calculated by REopt.ExistingBoiler
  - reoptjl/models.py&#58;ExistingBoilerInputs.emissions&#95;factor&#95;lb&#95;PM25&#95;per&#95;mmbtu
* - ExistingBoiler.emissions&#95;factor&#95;lb&#95;SO2&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of SO2 emitted per MMBTU of fuel burned.
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;ExistingBoiler.fuel&#95;type&#41;
  - Calculated by REopt.ExistingBoiler
  - reoptjl/models.py&#58;ExistingBoilerInputs.emissions&#95;factor&#95;lb&#95;SO2&#95;per&#95;mmbtu
* - ExistingBoiler.fuel&#95;cost&#95;per&#95;mmbtu
  - ArrayField
  - unknown
  - The ExistingBoiler default operating cost is zero. Please provide this field to include non&#45;zero BAU heating costs.The &#96;fuel&#95;cost&#95;per&#95;mmbtu&#96; can be a scalar, a list of 12 monthly values, or a time series of values for every time step.If a vector of length 8760, 17520, or 35040 is provided, it is adjusted to match timesteps per hour in the optimization.
  - &#91;&#93;
  - minimum&#58; 0
  - Required in the applicable context.
  - Transformed input; no standalone default asserted. Evidence&#58; existing&#45;boiler&#45;explicit.
  - reoptjl/models.py&#58;ExistingBoilerInputs.fuel&#95;cost&#95;per&#95;mmbtu
* - ExistingBoiler.fuel&#95;renewable&#95;energy&#95;fraction
  - FloatField
  - unknown
  - Fraction of the fuel considered renewable. Default depends on fuel type.
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;ExistingBoiler.fuel&#95;type&#41;
  - Calculated by REopt.ExistingBoiler
  - reoptjl/models.py&#58;ExistingBoilerInputs.fuel&#95;renewable&#95;energy&#95;fraction
* - ExistingBoiler.fuel&#95;type
  - TextField
  - unknown
  - Existing boiler fuel type, one of natural&#95;gas, landfill&#95;bio&#95;gas, propane, diesel&#95;oil
  - "natural&#95;gas"
  - Not declared
  - "natural&#95;gas"
  - "natural&#95;gas"
  - reoptjl/models.py&#58;ExistingBoilerInputs.fuel&#95;type
* - ExistingBoiler.installed&#95;cost&#95;dollars
  - FloatField
  - unknown
  - Cost incurred in BAU scenario, as well as Optimal if needed still, in dollars
  - 0.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ExistingBoilerInputs.installed&#95;cost&#95;dollars
* - ExistingBoiler.installed&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hour
  - FloatField
  - unknown
  - Thermal power capacity&#45;based cost incurred in BAU and only based on what's needed in Optimal scenario
  - 0.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 0.0
  - Transformed input; no standalone default asserted. Evidence&#58; existing&#45;boiler&#45;explicit.
  - reoptjl/models.py&#58;ExistingBoilerInputs.installed&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hour
* - ExistingBoiler.max&#95;thermal&#95;factor&#95;on&#95;peak&#95;load
  - FloatField
  - unknown
  - Factor on peak thermal LOAD which the boiler can supply
  - 1.25
  - maximum&#58; 5.0, minimum&#58; 1.0
  - 1.25
  - 1.25
  - reoptjl/models.py&#58;ExistingBoilerInputs.max&#95;thermal&#95;factor&#95;on&#95;peak&#95;load
* - ExistingBoiler.production&#95;type
  - TextField
  - unknown
  - Boiler thermal production type, hot water or steam
  - "hot&#95;water"
  - Not declared
  - "hot&#95;water"
  - "hot&#95;water"
  - reoptjl/models.py&#58;ExistingBoilerInputs.production&#95;type
* - ExistingBoiler.retire&#95;in&#95;optimal
  - BooleanField
  - unitless
  - Boolean indicator if the existing boiler is unavailable in the optimal case &#40;still used in BAU&#41;
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;ExistingBoilerInputs.retire&#95;in&#95;optimal
```

### Verified effective-value examples

These rows describe tested scenarios only. Omitted from a worker payload does not mean Julia assigns no default. A missing example is not evidence that a field has no default.

```{list-table}
:header-rows: 1

* - Field
  - Scenario
  - Stage
  - Observed result
  - Probe and source
* - ExistingBoiler.efficiency
  - Hot&#45;water production; efficiency omitted
  - In the worker payload for Julia
  - 80.00%
  - thermal&#45;declarations&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ExistingBoiler.efficiency
  - Steam production; efficiency omitted
  - In the worker payload for Julia
  - 75.00%
  - existing&#45;boiler&#45;propane&#45;defaults; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ExistingBoiler.efficiency
  - Steam production; efficiency supplied explicitly
  - In the worker payload for Julia
  - 85.00%
  - thermal&#45;declarations&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```
