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
* - ElectricHeater.can&#95;serve&#95;dhw
  - BooleanField
  - unitless
  - Boolean indicator if the electric heater can serve domestic hot water load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;ElectricHeaterInputs.can&#95;serve&#95;dhw
* - ElectricHeater.can&#95;serve&#95;process&#95;heat
  - BooleanField
  - unitless
  - Boolean indicator if the electric heater can serve process heat load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;ElectricHeaterInputs.can&#95;serve&#95;process&#95;heat
* - ElectricHeater.can&#95;serve&#95;space&#95;heating
  - BooleanField
  - unitless
  - Boolean indicator if the electric heater can serve space heating load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;ElectricHeaterInputs.can&#95;serve&#95;space&#95;heating
* - ElectricHeater.can&#95;supply&#95;steam&#95;turbine
  - BooleanField
  - unitless
  - If the boiler can supply steam to the steam turbine for electric production
  - true
  - Not declared
  - true
  - false
  - reoptjl/models.py&#58;ElectricHeaterInputs.can&#95;supply&#95;steam&#95;turbine
* - ElectricHeater.cop
  - FloatField
  - unknown
  - Electric heater system coefficient of performance &#40;COP&#41; &#40;ratio of usable thermal energy produced per unit electric energy consumed&#41;
  - 1.0
  - maximum&#58; 20, minimum&#58; 0.01
  - 1.0
  - 1.0
  - reoptjl/models.py&#58;ElectricHeaterInputs.cop
* - ElectricHeater.installed&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hour
  - FloatField
  - unknown
  - Thermal power&#45;based cost
  - 154902.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 154902.0
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;heater&#45;explicit.
  - reoptjl/models.py&#58;ElectricHeaterInputs.installed&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hour
* - ElectricHeater.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - 0.0
  - maximum&#58; 1, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ElectricHeaterInputs.macrs&#95;bonus&#95;fraction
* - ElectricHeater.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - 0
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - 0
  - 0
  - reoptjl/models.py&#58;ElectricHeaterInputs.macrs&#95;option&#95;years
* - ElectricHeater.max&#95;mmbtu&#95;per&#95;hour
  - FloatField
  - unknown
  - Maximum thermal power size
  - 10000000.0
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - 10000000.0
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;heater&#45;explicit.
  - reoptjl/models.py&#58;ElectricHeaterInputs.max&#95;mmbtu&#95;per&#95;hour
* - ElectricHeater.min&#95;mmbtu&#95;per&#95;hour
  - FloatField
  - unknown
  - Minimum thermal power size
  - 0.0
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - 0.0
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;heater&#45;explicit.
  - reoptjl/models.py&#58;ElectricHeaterInputs.min&#95;mmbtu&#95;per&#95;hour
* - ElectricHeater.om&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hour
  - FloatField
  - unknown
  - Thermal power&#45;based fixed O&#38;M cost
  - 0.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 0.0
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;heater&#45;explicit.
  - reoptjl/models.py&#58;ElectricHeaterInputs.om&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hour
```

### Reviewed API and standalone Julia differences

```{list-table}
:header-rows: 1

* - Field
  - Effective API
  - Standalone Julia
  - Context
  - Evidence
* - ElectricHeater.can&#95;supply&#95;steam&#95;turbine
  - true
  - false
  - Omitted input
  - thermal&#45;declarations&#45;omitted; electric&#45;heater&#45;defaults
```
