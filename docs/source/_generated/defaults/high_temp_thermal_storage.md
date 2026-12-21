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
* - HighTempThermalStorage.can&#95;serve&#95;dhw
  - BooleanField
  - unitless
  - Boolean indicator if hot thermal storage can serve space heating load
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.can&#95;serve&#95;dhw
* - HighTempThermalStorage.can&#95;serve&#95;process&#95;heat
  - BooleanField
  - unitless
  - Boolean indicator if hot thermal storage can serve process heat load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.can&#95;serve&#95;process&#95;heat
* - HighTempThermalStorage.can&#95;serve&#95;space&#95;heating
  - BooleanField
  - unitless
  - Boolean indicator if hot thermal storage can serve space heating load
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.can&#95;serve&#95;space&#95;heating
* - HighTempThermalStorage.cool&#95;temp&#95;degF
  - FloatField
  - unknown
  - Cold&#45;side return water temperature from the heating load to the HotTES &#40;bottom of tank&#41;
  - 554.0
  - maximum&#58; 2000.0, minimum&#58; 200.0
  - 554.0
  - 554.0
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.cool&#95;temp&#95;degF
* - HighTempThermalStorage.hot&#95;temp&#95;degF
  - FloatField
  - unknown
  - Hot&#45;side supply water temperature from HotTES &#40;top of tank&#41; to the heating load
  - 1065.0
  - maximum&#58; 2000.0, minimum&#58; 200.0
  - 1065.0
  - 1065.0
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.hot&#95;temp&#95;degF
* - HighTempThermalStorage.installed&#95;cost&#95;per&#95;kwh
  - FloatField
  - unknown
  - Installed hot TES cost in &#36;/kwh
  - 86.0
  - maximum&#58; 10000.0, minimum&#58; 0
  - 86.0
  - 86.0
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.installed&#95;cost&#95;per&#95;kwh
* - HighTempThermalStorage.internal&#95;efficiency&#95;fraction
  - FloatField
  - unknown
  - Thermal losses due to mixing from thermal power entering or leaving tank
  - 0.999999
  - maximum&#58; 1.0, minimum&#58; 0
  - 0.999999
  - 0.999999
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.internal&#95;efficiency&#95;fraction
* - HighTempThermalStorage.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.HighTempThermalStorage
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.macrs&#95;bonus&#95;fraction
* - HighTempThermalStorage.macrs&#95;itc&#95;reduction
  - FloatField
  - unknown
  - Percent of the ITC value by which depreciable basis is reduced
  - 0.0
  - maximum&#58; 1, minimum&#58; 0
  - 0.0
  - Transformed input; no standalone default asserted. Evidence&#58; high&#45;temp&#45;storage&#45;macrs&#45;basis&#45;explicit.
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.macrs&#95;itc&#95;reduction
* - HighTempThermalStorage.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - No value assigned at this stage.
  - Calculated by REopt.HighTempThermalStorage
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.macrs&#95;option&#95;years
* - HighTempThermalStorage.max&#95;kwh
  - FloatField
  - unknown
  - Maximum TES volume &#40;energy&#41; size constraint for optimization. Set to zero to disable storage
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.max&#95;kwh
* - HighTempThermalStorage.min&#95;kwh
  - FloatField
  - unknown
  - Minimum TES volume &#40;energy&#41; size constraint for optimization
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.min&#95;kwh
* - HighTempThermalStorage.num&#95;charge&#95;hours
  - FloatField
  - unknown
  - Number of charge hours
  - 4.0
  - maximum&#58; 10000.0, minimum&#58; 0
  - 4.0
  - 4.0
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.num&#95;charge&#95;hours
* - HighTempThermalStorage.num&#95;discharge&#95;hours
  - FloatField
  - unknown
  - Number of charge hours
  - 10.0
  - maximum&#58; 10000.0, minimum&#58; 0
  - 10.0
  - 10.0
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.num&#95;discharge&#95;hours
* - HighTempThermalStorage.om&#95;cost&#95;per&#95;kwh
  - FloatField
  - unknown
  - Annual hot TES operations and maintenance costs in &#36;/kwh
  - 0.0
  - maximum&#58; 1000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.om&#95;cost&#95;per&#95;kwh
* - HighTempThermalStorage.one&#95;direction&#95;flow
  - BooleanField
  - unitless
  - Boolean indicator if hot thermal storage can only
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.one&#95;direction&#95;flow
* - HighTempThermalStorage.soc&#95;init&#95;fraction
  - FloatField
  - unknown
  - Battery state of charge at first hour of optimization as fraction of energy capacity.
  - 0.5
  - maximum&#58; 1.0, minimum&#58; 0
  - 0.5
  - 0.5
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.soc&#95;init&#95;fraction
* - HighTempThermalStorage.soc&#95;min&#95;fraction
  - FloatField
  - unknown
  - Minimum allowable battery state of charge as fraction of energy capacity.
  - 0.1
  - maximum&#58; 1.0, minimum&#58; 0
  - 0.1
  - 0.1
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.soc&#95;min&#95;fraction
* - HighTempThermalStorage.supply&#95;turbine&#95;only
  - BooleanField
  - unitless
  - Boolean indicator if hot thermal storage can serve only steam turbine
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.supply&#95;turbine&#95;only
* - HighTempThermalStorage.thermal&#95;decay&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Thermal energy&#45;based cost of TES &#40;e.g. volume of the tank&#41;
  - 0.0004
  - maximum&#58; 1.0, minimum&#58; 0
  - 0.0004
  - 0.0004
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.thermal&#95;decay&#95;rate&#95;fraction
* - HighTempThermalStorage.total&#95;itc&#95;fraction
  - FloatField
  - unknown
  - Total investment tax credit in percent applied toward capital costs
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.HighTempThermalStorage
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.total&#95;itc&#95;fraction
* - HighTempThermalStorage.total&#95;rebate&#95;per&#95;kwh
  - FloatField
  - unknown
  - Rebate per unit installed energy capacity
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;HighTempThermalStorageInputs.total&#95;rebate&#95;per&#95;kwh
```

- **Deferred pending verification:** fluid. Omit from the generated reference until v3 acceptance and forwarding are verified.
