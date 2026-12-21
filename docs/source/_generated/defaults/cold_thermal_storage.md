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
* - ColdThermalStorage.cool&#95;water&#95;temp&#95;degF
  - FloatField
  - unknown
  - Cold&#45;side supply water temperature from ColdTES &#40;top of tank&#41; to the heating load
  - 44.0
  - maximum&#58; 200.0, minimum&#58; 33.0
  - 44.0
  - 44.0
  - reoptjl/models.py&#58;ColdThermalStorageInputs.cool&#95;water&#95;temp&#95;degF
* - ColdThermalStorage.hot&#95;water&#95;temp&#95;degF
  - FloatField
  - unknown
  - Cold&#45;side return water temperature from the heating load to the ColdTES &#40;bottom of tank&#41;
  - 56.0
  - maximum&#58; 210.0, minimum&#58; 40.0
  - 56.0
  - 56.0
  - reoptjl/models.py&#58;ColdThermalStorageInputs.hot&#95;water&#95;temp&#95;degF
* - ColdThermalStorage.installed&#95;cost&#95;per&#95;gal
  - FloatField
  - unknown
  - Installed cold TES cost in &#36;/gal
  - 1.9
  - maximum&#58; 10000.0, minimum&#58; 0
  - 1.9
  - 1.9
  - reoptjl/models.py&#58;ColdThermalStorageInputs.installed&#95;cost&#95;per&#95;gal
* - ColdThermalStorage.internal&#95;efficiency&#95;fraction
  - FloatField
  - unknown
  - Thermal losses due to mixing from thermal power entering or leaving tank
  - 0.999999
  - maximum&#58; 1.0, minimum&#58; 0
  - 0.999999
  - 0.999999
  - reoptjl/models.py&#58;ColdThermalStorageInputs.internal&#95;efficiency&#95;fraction
* - ColdThermalStorage.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ColdThermalStorage
  - reoptjl/models.py&#58;ColdThermalStorageInputs.macrs&#95;bonus&#95;fraction
* - ColdThermalStorage.macrs&#95;itc&#95;reduction
  - FloatField
  - unknown
  - Percent of the ITC value by which depreciable basis is reduced
  - 0.0
  - maximum&#58; 1, minimum&#58; 0
  - 0.0
  - Transformed input; no standalone default asserted. Evidence&#58; cold&#45;storage&#45;macrs&#45;basis&#45;explicit.
  - reoptjl/models.py&#58;ColdThermalStorageInputs.macrs&#95;itc&#95;reduction
* - ColdThermalStorage.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - No value assigned at this stage.
  - Calculated by REopt.ColdThermalStorage
  - reoptjl/models.py&#58;ColdThermalStorageInputs.macrs&#95;option&#95;years
* - ColdThermalStorage.max&#95;gal
  - FloatField
  - unknown
  - Maximum TES volume &#40;energy&#41; size constraint for optimization. Set to zero to disable storage
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ColdThermalStorageInputs.max&#95;gal
* - ColdThermalStorage.min&#95;gal
  - FloatField
  - unknown
  - Minimum TES volume &#40;energy&#41; size constraint for optimization
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ColdThermalStorageInputs.min&#95;gal
* - ColdThermalStorage.om&#95;cost&#95;per&#95;gal
  - FloatField
  - unknown
  - Annual cold TES operations and maintenance costs in &#36;/gal
  - 0.0
  - maximum&#58; 1000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ColdThermalStorageInputs.om&#95;cost&#95;per&#95;gal
* - ColdThermalStorage.soc&#95;init&#95;fraction
  - FloatField
  - unknown
  - Battery state of charge at first hour of optimization as fraction of energy capacity.
  - 0.5
  - maximum&#58; 1.0, minimum&#58; 0
  - 0.5
  - 0.5
  - reoptjl/models.py&#58;ColdThermalStorageInputs.soc&#95;init&#95;fraction
* - ColdThermalStorage.soc&#95;min&#95;fraction
  - FloatField
  - unknown
  - Minimum allowable battery state of charge as fraction of energy capacity.
  - 0.1
  - maximum&#58; 1.0, minimum&#58; 0
  - 0.1
  - 0.1
  - reoptjl/models.py&#58;ColdThermalStorageInputs.soc&#95;min&#95;fraction
* - ColdThermalStorage.thermal&#95;decay&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Thermal energy&#45;based cost of TES &#40;e.g. volume of the tank&#41;
  - 0.0004
  - maximum&#58; 1.0, minimum&#58; 0
  - 0.0004
  - 0.0004
  - reoptjl/models.py&#58;ColdThermalStorageInputs.thermal&#95;decay&#95;rate&#95;fraction
* - ColdThermalStorage.total&#95;itc&#95;fraction
  - FloatField
  - unknown
  - Total investment tax credit in percent applied toward capital costs
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ColdThermalStorage
  - reoptjl/models.py&#58;ColdThermalStorageInputs.total&#95;itc&#95;fraction
* - ColdThermalStorage.total&#95;rebate&#95;per&#95;kwh
  - FloatField
  - unknown
  - Rebate per unit installed energy capacity
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ColdThermalStorageInputs.total&#95;rebate&#95;per&#95;kwh
```
