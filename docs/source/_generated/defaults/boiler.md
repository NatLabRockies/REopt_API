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
* - Boiler.can&#95;serve&#95;dhw
  - BooleanField
  - unitless
  - Boolean indicator if boiler can serve domestic hot water load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;BoilerInputs.can&#95;serve&#95;dhw
* - Boiler.can&#95;serve&#95;process&#95;heat
  - BooleanField
  - unitless
  - Boolean indicator if boiler can serve process heat load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;BoilerInputs.can&#95;serve&#95;process&#95;heat
* - Boiler.can&#95;serve&#95;space&#95;heating
  - BooleanField
  - unitless
  - Boolean indicator if boiler can serve space heating load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;BoilerInputs.can&#95;serve&#95;space&#95;heating
* - Boiler.can&#95;supply&#95;steam&#95;turbine
  - BooleanField
  - unitless
  - If the boiler can supply steam to the steam turbine for electric production
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;BoilerInputs.can&#95;supply&#95;steam&#95;turbine
* - Boiler.efficiency
  - FloatField
  - unknown
  - New boiler system efficiency &#45; conversion of fuel to usable heating thermal energy.
  - 0.8
  - maximum&#58; 1.0, minimum&#58; 0.0
  - 0.8
  - 0.8
  - reoptjl/models.py&#58;BoilerInputs.efficiency
* - Boiler.fuel&#95;cost&#95;per&#95;mmbtu
  - ArrayField
  - unknown
  - Fuel cost in &#91;&#36;/MMBtu&#93;
  - &#91;&#93;
  - minimum&#58; 0
  - Required in the applicable context.
  - Transformed input; no standalone default asserted. Evidence&#58; boiler&#45;explicit.
  - reoptjl/models.py&#58;BoilerInputs.fuel&#95;cost&#95;per&#95;mmbtu
* - Boiler.fuel&#95;type
  - TextField
  - unknown
  - Existing boiler fuel type, one of natural&#95;gas, landfill&#95;bio&#95;gas, propane, diesel&#95;oil, uranium
  - "natural&#95;gas"
  - Not declared
  - "natural&#95;gas"
  - "natural&#95;gas"
  - reoptjl/models.py&#58;BoilerInputs.fuel&#95;type
* - Boiler.installed&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hour
  - FloatField
  - unknown
  - Thermal power&#45;based cost
  - 293000.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 293000.0
  - Transformed input; no standalone default asserted. Evidence&#58; boiler&#45;explicit.
  - reoptjl/models.py&#58;BoilerInputs.installed&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hour
* - Boiler.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - 0.0
  - maximum&#58; 1, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;BoilerInputs.macrs&#95;bonus&#95;fraction
* - Boiler.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - 0
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - 0
  - 0
  - reoptjl/models.py&#58;BoilerInputs.macrs&#95;option&#95;years
* - Boiler.max&#95;mmbtu&#95;per&#95;hour
  - FloatField
  - unknown
  - Maximum thermal power size
  - 10000000.0
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - 10000000.0
  - Transformed input; no standalone default asserted. Evidence&#58; boiler&#45;explicit.
  - reoptjl/models.py&#58;BoilerInputs.max&#95;mmbtu&#95;per&#95;hour
* - Boiler.min&#95;mmbtu&#95;per&#95;hour
  - FloatField
  - unknown
  - Minimum thermal power size
  - 0.0
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - 0.0
  - Transformed input; no standalone default asserted. Evidence&#58; boiler&#45;explicit.
  - reoptjl/models.py&#58;BoilerInputs.min&#95;mmbtu&#95;per&#95;hour
* - Boiler.om&#95;cost&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Thermal energy&#45;based variable O&#38;M cost
  - 0.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 0.0
  - Transformed input; no standalone default asserted. Evidence&#58; boiler&#45;explicit.
  - reoptjl/models.py&#58;BoilerInputs.om&#95;cost&#95;per&#95;mmbtu
* - Boiler.om&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hour
  - FloatField
  - unknown
  - Thermal power&#45;based fixed O&#38;M cost
  - 2930.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 2930.0
  - Transformed input; no standalone default asserted. Evidence&#58; boiler&#45;explicit.
  - reoptjl/models.py&#58;BoilerInputs.om&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hour
```
