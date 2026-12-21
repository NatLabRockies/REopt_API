<!-- GENERATED REFERENCE: DO NOT EDIT -->

**v3 output metadata.** A listed field is not a guarantee that every job returns it.

```{list-table}
:header-rows: 1

* - Field
  - Django type
  - Units
  - Description
  - Source
* - CoolingLoad.annual&#95;calculated&#95;tonhour
  - FloatField
  - unknown
  - Annual site total cooling load &#91;tonhr&#93;
  - reoptjl/models.py&#58;CoolingLoadOutputs.annual&#95;calculated&#95;tonhour
* - CoolingLoad.annual&#95;electric&#95;chiller&#95;base&#95;load&#95;kwh
  - FloatField
  - unknown
  - Annual total base load drawn from chiller &#91;kWh&#45;electric&#93;
  - reoptjl/models.py&#58;CoolingLoadOutputs.annual&#95;electric&#95;chiller&#95;base&#95;load&#95;kwh
* - CoolingLoad.electric&#95;chiller&#95;base&#95;load&#95;series&#95;kw
  - ArrayField
  - unknown
  - Hourly total base load drawn from chiller &#91;kW&#45;electric&#93;
  - reoptjl/models.py&#58;CoolingLoadOutputs.electric&#95;chiller&#95;base&#95;load&#95;series&#95;kw
* - CoolingLoad.load&#95;series&#95;ton
  - ArrayField
  - unknown
  - Hourly total cooling load &#91;ton&#93;
  - reoptjl/models.py&#58;CoolingLoadOutputs.load&#95;series&#95;ton
```
