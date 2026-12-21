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
* - AbsorptionChiller.cop&#95;electric
  - FloatField
  - unknown
  - Absorption chiller electric consumption CoP from cooling tower heat rejection &#45; conversion of electric power input to usable cooling thermal energy output
  - 14.1
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 14.1
  - 14.1
  - reoptjl/models.py&#58;AbsorptionChillerInputs.cop&#95;electric
* - AbsorptionChiller.cop&#95;thermal
  - FloatField
  - unknown
  - Absorption chiller system coefficient of performance &#45; conversion of hot thermal power input to usable cooling thermal energy output
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.AbsorptionChiller
  - reoptjl/models.py&#58;AbsorptionChillerInputs.cop&#95;thermal
* - AbsorptionChiller.heating&#95;load&#95;input
  - TextField
  - unknown
  - Absorption chiller heat input &#45; determines what heating load is added to by absorption chiller use
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - "DomesticHotWater"
  - reoptjl/models.py&#58;AbsorptionChillerInputs.heating&#95;load&#95;input
* - AbsorptionChiller.installed&#95;cost&#95;per&#95;ton
  - FloatField
  - unknown
  - Thermal power&#45;based cost of absorption chiller &#91;&#36;/ton&#93; &#40;3.5 ton to 1 kWt&#41;
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.AbsorptionChiller
  - reoptjl/models.py&#58;AbsorptionChillerInputs.installed&#95;cost&#95;per&#95;ton
* - AbsorptionChiller.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - 0.0
  - maximum&#58; 1, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;AbsorptionChillerInputs.macrs&#95;bonus&#95;fraction
* - AbsorptionChiller.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - 0
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - 0
  - 0.0
  - reoptjl/models.py&#58;AbsorptionChillerInputs.macrs&#95;option&#95;years
* - AbsorptionChiller.max&#95;ton
  - FloatField
  - unknown
  - Maximum thermal power size constraint for optimization &#91;ton&#93;
  - 100000000.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 100000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;AbsorptionChillerInputs.max&#95;ton
* - AbsorptionChiller.min&#95;ton
  - FloatField
  - unknown
  - Minimum thermal power size constraint for optimization &#91;ton&#93;
  - 0.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;AbsorptionChillerInputs.min&#95;ton
* - AbsorptionChiller.om&#95;cost&#95;per&#95;ton
  - FloatField
  - unknown
  - Yearly fixed O&#38;M cost &#91;&#36;/ton&#93;
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.AbsorptionChiller
  - reoptjl/models.py&#58;AbsorptionChillerInputs.om&#95;cost&#95;per&#95;ton
* - AbsorptionChiller.thermal&#95;consumption&#95;hot&#95;water&#95;or&#95;steam
  - TextField
  - unknown
  - Boiler thermal production type, hot water or steam
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Calculated by REopt.AbsorptionChiller
  - reoptjl/models.py&#58;AbsorptionChillerInputs.thermal&#95;consumption&#95;hot&#95;water&#95;or&#95;steam
```

### Reviewed API and standalone Julia differences

```{list-table}
:header-rows: 1

* - Field
  - Effective API
  - Standalone Julia
  - Context
  - Evidence
* - AbsorptionChiller.max&#95;ton
  - 100000000.0
  - 10000000000.0
  - Omitted input
  - heat&#45;tech&#45;omitted; absorption&#45;chiller&#45;small&#45;hot&#45;water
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
* - AbsorptionChiller.cop&#95;thermal
  - Thermal COP omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - heat&#45;tech&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - AbsorptionChiller.cop&#95;thermal
  - Thermal COP supplied explicitly
  - In the worker payload for Julia
  - 0.75
  - heat&#45;tech&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```
