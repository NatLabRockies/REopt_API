<!-- GENERATED REFERENCE: DO NOT EDIT -->

**v3 output metadata.** A listed field is not a guarantee that every job returns it.

```{list-table}
:header-rows: 1

* - Field
  - Django type
  - Units
  - Description
  - Source
* - ElectricLoad.annual&#95;calculated&#95;kwh
  - FloatField
  - unknown
  - Annual energy consumption calculated by summing up load&#95;series&#95;kw. Does not include electric load for any new heating or cooling techs.
  - reoptjl/models.py&#58;ElectricLoadOutputs.annual&#95;calculated&#95;kwh
* - ElectricLoad.annual&#95;electric&#95;load&#95;with&#95;thermal&#95;conversions&#95;kwh
  - FloatField
  - unknown
  - Total end&#45;use electrical load, including electrified heating and cooling end&#45;use load.
  - reoptjl/models.py&#58;ElectricLoadOutputs.annual&#95;electric&#95;load&#95;with&#95;thermal&#95;conversions&#95;kwh
* - ElectricLoad.annual&#95;peak&#95;kw
  - FloatField
  - unknown
  - Annual peak energy demand determined from load&#95;series&#95;kw. Does not include electric load for any new heating or cooling techs.
  - reoptjl/models.py&#58;ElectricLoadOutputs.annual&#95;peak&#95;kw
* - ElectricLoad.bau&#95;critical&#95;load&#95;met
  - BooleanField
  - unitless
  - Boolean for if the critical load is met by the existing technologies in the BAU scenario.
  - reoptjl/models.py&#58;ElectricLoadOutputs.bau&#95;critical&#95;load&#95;met
* - ElectricLoad.bau&#95;critical&#95;load&#95;met&#95;time&#95;steps
  - IntegerField
  - unknown
  - Number of time steps the existing system can sustain the critical load.
  - reoptjl/models.py&#58;ElectricLoadOutputs.bau&#95;critical&#95;load&#95;met&#95;time&#95;steps
* - ElectricLoad.critical&#95;load&#95;series&#95;kw
  - ArrayField
  - unknown
  - Hourly critical load for outage simulator. Values are either uploaded by user, or determined from typical load &#40;either uploaded or simulated&#41; and critical&#95;load&#95;fraction.
  - reoptjl/models.py&#58;ElectricLoadOutputs.critical&#95;load&#95;series&#95;kw
* - ElectricLoad.load&#95;series&#95;kw
  - ArrayField
  - unknown
  - Annual time series of BAU electric load. Does not include electric load for any new heating or cooling techs.
  - reoptjl/models.py&#58;ElectricLoadOutputs.load&#95;series&#95;kw
* - ElectricLoad.monthly&#95;calculated&#95;kwh
  - ArrayField
  - unknown
  - Monthly energy consumption calculated by summing up load&#95;series&#95;kw. Does not include electric load for any new heating or cooling techs.
  - reoptjl/models.py&#58;ElectricLoadOutputs.monthly&#95;calculated&#95;kwh
* - ElectricLoad.monthly&#95;peaks&#95;kw
  - ArrayField
  - unknown
  - Monthly peak energy demand determined from load&#95;series&#95;kw. Does not include electric load for any new heating or cooling techs.
  - reoptjl/models.py&#58;ElectricLoadOutputs.monthly&#95;peaks&#95;kw
* - ElectricLoad.offgrid&#95;annual&#95;oper&#95;res&#95;provided&#95;series&#95;kwh
  - ArrayField
  - unknown
  - Total operating reserves provided on an annual basis, for off&#45;grid scenarios only
  - reoptjl/models.py&#58;ElectricLoadOutputs.offgrid&#95;annual&#95;oper&#95;res&#95;provided&#95;series&#95;kwh
* - ElectricLoad.offgrid&#95;annual&#95;oper&#95;res&#95;required&#95;series&#95;kwh
  - ArrayField
  - unknown
  - Total operating reserves required &#40;for load and techs&#41; on an annual basis, for off&#45;grid scenarios only
  - reoptjl/models.py&#58;ElectricLoadOutputs.offgrid&#95;annual&#95;oper&#95;res&#95;required&#95;series&#95;kwh
* - ElectricLoad.offgrid&#95;load&#95;met&#95;fraction
  - FloatField
  - unknown
  - Percentage of total electric load met on an annual basis, for off&#45;grid scenarios only
  - reoptjl/models.py&#58;ElectricLoadOutputs.offgrid&#95;load&#95;met&#95;fraction
* - ElectricLoad.offgrid&#95;load&#95;met&#95;series&#95;kw
  - ArrayField
  - unknown
  - Percentage of total electric load met on an annual basis, for off&#45;grid scenarios only
  - reoptjl/models.py&#58;ElectricLoadOutputs.offgrid&#95;load&#95;met&#95;series&#95;kw
```
