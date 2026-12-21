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
* - CST.acres&#95;per&#95;kw
  - FloatField
  - unknown
  - Power density for CST
  - 0.000939
  - maximum&#58; 1000.0, minimum&#58; 0
  - 0.000939
  - Calculated by REopt.CST
  - reoptjl/models.py&#58;CSTInputs.acres&#95;per&#95;kw
* - CST.can&#95;serve&#95;dhw
  - BooleanField
  - unitless
  - Boolean indicator if CST can serve hot water load
  - false
  - Not declared
  - false
  - Calculated by REopt.CST
  - reoptjl/models.py&#58;CSTInputs.can&#95;serve&#95;dhw
* - CST.can&#95;serve&#95;process&#95;heat
  - BooleanField
  - unitless
  - Boolean indicator if CST can serve process heat load
  - true
  - Not declared
  - true
  - Calculated by REopt.CST
  - reoptjl/models.py&#58;CSTInputs.can&#95;serve&#95;process&#95;heat
* - CST.can&#95;serve&#95;space&#95;heating
  - BooleanField
  - unitless
  - Boolean indicator if CST can serve space heating load
  - false
  - Not declared
  - false
  - Calculated by REopt.CST
  - reoptjl/models.py&#58;CSTInputs.can&#95;serve&#95;space&#95;heating
* - CST.can&#95;supply&#95;steam&#95;turbine
  - BooleanField
  - unitless
  - Boolean indicator if CST can supply steam to the steam turbine for electric production
  - false
  - Not declared
  - false
  - Calculated by REopt.CST
  - reoptjl/models.py&#58;CSTInputs.can&#95;supply&#95;steam&#95;turbine
* - CST.can&#95;waste&#95;heat
  - BooleanField
  - unitless
  - Boolean indicator if CST waste &#40;not use&#41; heat relative to its potential production
  - true
  - Not declared
  - true
  - Calculated by REopt.CST
  - reoptjl/models.py&#58;CSTInputs.can&#95;waste&#95;heat
* - CST.charge&#95;storage&#95;only
  - BooleanField
  - unitless
  - Boolean indicator if CST can only supply hot TES
  - false
  - Not declared
  - false
  - Calculated by REopt.CST
  - reoptjl/models.py&#58;CSTInputs.charge&#95;storage&#95;only
* - CST.elec&#95;consumption&#95;factor&#95;series
  - ArrayField
  - unknown
  - Optional user&#45;defined electricity consumption factors for CST.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; cst&#45;mst.
  - reoptjl/models.py&#58;CSTInputs.elec&#95;consumption&#95;factor&#95;series
* - CST.emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of CO2 emitted per MMBTU of fuel burned.
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - No value assigned at this stage.
  - 0.0
  - reoptjl/models.py&#58;CSTInputs.emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;mmbtu
* - CST.emissions&#95;factor&#95;lb&#95;NOx&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of CO2 emitted per MMBTU of fuel burned.
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - No value assigned at this stage.
  - 0.0
  - reoptjl/models.py&#58;CSTInputs.emissions&#95;factor&#95;lb&#95;NOx&#95;per&#95;mmbtu
* - CST.emissions&#95;factor&#95;lb&#95;PM25&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of CO2 emitted per MMBTU of fuel burned.
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - No value assigned at this stage.
  - 0.0
  - reoptjl/models.py&#58;CSTInputs.emissions&#95;factor&#95;lb&#95;PM25&#95;per&#95;mmbtu
* - CST.emissions&#95;factor&#95;lb&#95;SO2&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of CO2 emitted per MMBTU of fuel burned.
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - No value assigned at this stage.
  - 0.0
  - reoptjl/models.py&#58;CSTInputs.emissions&#95;factor&#95;lb&#95;SO2&#95;per&#95;mmbtu
* - CST.inlet&#95;temp&#95;degF
  - FloatField
  - unknown
  - This is the temperature at which your process needs the heat transfer fluid specified above to be at when entering your facility. In other words, this is your 'hot' temperature.
  - 400
  - maximum&#58; 750, minimum&#58; 0
  - 400
  - 400.0
  - reoptjl/models.py&#58;CSTInputs.inlet&#95;temp&#95;degF
* - CST.installed&#95;cost&#95;per&#95;kw
  - FloatField
  - unknown
  - Installed CST cost in &#36;/kW
  - 2200.0
  - maximum&#58; 100000.0, minimum&#58; 0
  - 2200.0
  - Calculated by REopt.CST
  - reoptjl/models.py&#58;CSTInputs.installed&#95;cost&#95;per&#95;kw
* - CST.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - 0.0
  - maximum&#58; 1, minimum&#58; 0
  - 0.0
  - Calculated by REopt.CST
  - reoptjl/models.py&#58;CSTInputs.macrs&#95;bonus&#95;fraction
* - CST.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - 0
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - 0
  - Calculated by REopt.CST
  - reoptjl/models.py&#58;CSTInputs.macrs&#95;option&#95;years
* - CST.max&#95;kw
  - FloatField
  - unknown
  - Maximum CST size constraint for optimization &#40;upper bound on additional capacity beyond existing&#95;kw&#41;. Set to zero to disable PV
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;CSTInputs.max&#95;kw
* - CST.min&#95;kw
  - FloatField
  - unknown
  - Minimum CST size constraint for optimization.
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;CSTInputs.min&#95;kw
* - CST.om&#95;cost&#95;per&#95;kw
  - FloatField
  - unknown
  - Annual CST operations and maintenance costs in &#36;/kW
  - 33.0
  - maximum&#58; 1000.0, minimum&#58; 0
  - 33.0
  - Calculated by REopt.CST
  - reoptjl/models.py&#58;CSTInputs.om&#95;cost&#95;per&#95;kw
* - CST.om&#95;cost&#95;per&#95;kwh
  - FloatField
  - unknown
  - Annual CST operations and maintenance costs in &#36;/kWh
  - 0.0
  - maximum&#58; 1000.0, minimum&#58; 0
  - 0.0
  - Calculated by REopt.CST
  - reoptjl/models.py&#58;CSTInputs.om&#95;cost&#95;per&#95;kwh
* - CST.outlet&#95;temp&#95;degF
  - FloatField
  - unknown
  - This is the temperature at which your the heat transfer fluid specified above returns from your process after heat has been extracted. In other words, this is your cold' temperature. If you have an open system, the inlet temperature will be assumed to be ambient temperature &#40;20 C / 68 F&#41;.
  - 70
  - maximum&#58; 750, minimum&#58; 0
  - 70
  - 70.0
  - reoptjl/models.py&#58;CSTInputs.outlet&#95;temp&#95;degF
* - CST.production&#95;factor
  - ArrayField
  - unknown
  - Optional user&#45;defined production factors for CST.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; cst&#45;mst.
  - reoptjl/models.py&#58;CSTInputs.production&#95;factor
* - CST.tech&#95;type
  - TextField
  - unknown
  - Type of CST you want to implement into your system
  - "ptc"
  - Not declared
  - "ptc"
  - "ptc"
  - reoptjl/models.py&#58;CSTInputs.tech&#95;type
```

### Reviewed API and standalone Julia differences

```{list-table}
:header-rows: 1

* - Field
  - Effective API
  - Standalone Julia
  - Context
  - Evidence
* - CST.max&#95;kw
  - 1000000000.0
  - 10000000000.0
  - Omitted input
  - heat&#45;tech&#45;omitted; cst&#45;default&#45;type
```
