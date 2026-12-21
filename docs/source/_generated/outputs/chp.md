<!-- GENERATED REFERENCE: DO NOT EDIT -->

**v3 output metadata.** A listed field is not a guarantee that every job returns it.

```{list-table}
:header-rows: 1

* - Field
  - Django type
  - Units
  - Description
  - Source
* - CHP.annual&#95;electric&#95;production&#95;kwh
  - FloatField
  - unknown
  - Electric energy produced in a year &#91;kWh&#93;
  - reoptjl/models.py&#58;CHPOutputs.annual&#95;electric&#95;production&#95;kwh
* - CHP.annual&#95;electric&#95;production&#95;kwh&#95;bau
  - FloatField
  - unknown
  - Electric energy produced in a year by the existing CHP system in BAU &#91;kWh&#93;
  - reoptjl/models.py&#58;CHPOutputs.annual&#95;electric&#95;production&#95;kwh&#95;bau
* - CHP.annual&#95;fuel2&#95;consumption&#95;mmbtu
  - FloatField
  - unknown
  - Fuel2 consumed in a year &#91;MMBtu&#93;. Only for dual&#45;fuel CHP. annual&#95;fuel&#95;consumption&#95;mmbtu is the combined fuel and fuel2 total
  - reoptjl/models.py&#58;CHPOutputs.annual&#95;fuel2&#95;consumption&#95;mmbtu
* - CHP.annual&#95;fuel&#95;consumption&#95;mmbtu
  - FloatField
  - unknown
  - Fuel consumed in a year &#91;MMBtu&#93;
  - reoptjl/models.py&#58;CHPOutputs.annual&#95;fuel&#95;consumption&#95;mmbtu
* - CHP.annual&#95;fuel&#95;consumption&#95;mmbtu&#95;bau
  - FloatField
  - unknown
  - Fuel consumed in a year by the existing CHP system in BAU &#91;MMBtu&#93;
  - reoptjl/models.py&#58;CHPOutputs.annual&#95;fuel&#95;consumption&#95;mmbtu&#95;bau
* - CHP.annual&#95;supplementary&#95;firing&#95;thermal&#95;production&#95;mmbtu
  - FloatField
  - unknown
  - Supplementary firing thermal energy produced in a year &#91;MMBtu&#93;
  - reoptjl/models.py&#58;CHPOutputs.annual&#95;supplementary&#95;firing&#95;thermal&#95;production&#95;mmbtu
* - CHP.annual&#95;thermal&#95;curtailed&#95;mmbtu
  - FloatField
  - unknown
  - Thermal energy wasted/unused/vented in a year &#91;MMBtu&#93;
  - reoptjl/models.py&#58;CHPOutputs.annual&#95;thermal&#95;curtailed&#95;mmbtu
* - CHP.annual&#95;thermal&#95;curtailed&#95;mmbtu&#95;bau
  - FloatField
  - unknown
  - Thermal energy wasted/unused/vented in a year by the existing CHP system in BAU &#91;MMBtu&#93;
  - reoptjl/models.py&#58;CHPOutputs.annual&#95;thermal&#95;curtailed&#95;mmbtu&#95;bau
* - CHP.annual&#95;thermal&#95;production&#95;mmbtu
  - FloatField
  - unknown
  - Thermal energy produced in a year &#91;MMBtu&#93;
  - reoptjl/models.py&#58;CHPOutputs.annual&#95;thermal&#95;production&#95;mmbtu
* - CHP.annual&#95;thermal&#95;production&#95;mmbtu&#95;bau
  - FloatField
  - unknown
  - Thermal energy produced in a year by the existing CHP system in BAU &#91;MMBtu&#93;
  - reoptjl/models.py&#58;CHPOutputs.annual&#95;thermal&#95;production&#95;mmbtu&#95;bau
* - CHP.electric&#95;curtailed&#95;series&#95;kw
  - ArrayField
  - unknown
  - Electric power curtailed time&#45;series array &#91;kW&#93;
  - reoptjl/models.py&#58;CHPOutputs.electric&#95;curtailed&#95;series&#95;kw
* - CHP.electric&#95;production&#95;series&#95;kw
  - ArrayField
  - unknown
  - Electric power production time&#45;series array &#91;kW&#93;
  - reoptjl/models.py&#58;CHPOutputs.electric&#95;production&#95;series&#95;kw
* - CHP.electric&#95;to&#95;grid&#95;series&#95;kw
  - ArrayField
  - unknown
  - Electric power exported time&#45;series array &#91;kW&#93;
  - reoptjl/models.py&#58;CHPOutputs.electric&#95;to&#95;grid&#95;series&#95;kw
* - CHP.electric&#95;to&#95;load&#95;series&#95;kw
  - ArrayField
  - unknown
  - Electric power serving the electric load time&#45;series array &#91;kW&#93;
  - reoptjl/models.py&#58;CHPOutputs.electric&#95;to&#95;load&#95;series&#95;kw
* - CHP.electric&#95;to&#95;storage&#95;series&#95;kw
  - ArrayField
  - unknown
  - Electric power to charge the battery storage time&#45;series array &#91;kW&#93;
  - reoptjl/models.py&#58;CHPOutputs.electric&#95;to&#95;storage&#95;series&#95;kw
* - CHP.initial&#95;capital&#95;costs
  - FloatField
  - unknown
  - Initial capital costs of the CHP system, before incentives &#91;&#36;&#93;
  - reoptjl/models.py&#58;CHPOutputs.initial&#95;capital&#95;costs
* - CHP.lifecycle&#95;fuel2&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Present value of cost of fuel2 consumed by the CHP system, after tax &#91;&#36;&#93;. Only for dual&#45;fuel CHP. lifecycle&#95;fuel&#95;cost&#95;after&#95;tax is the combined fuel and fuel2 total
  - reoptjl/models.py&#58;CHPOutputs.lifecycle&#95;fuel2&#95;cost&#95;after&#95;tax
* - CHP.lifecycle&#95;fuel&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Present value of cost of fuel consumed by the CHP system, after tax &#91;&#36;&#93;
  - reoptjl/models.py&#58;CHPOutputs.lifecycle&#95;fuel&#95;cost&#95;after&#95;tax
* - CHP.lifecycle&#95;fuel&#95;cost&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Present value of cost of fuel consumed by the existing CHP system in BAU, after tax &#91;&#36;&#93;
  - reoptjl/models.py&#58;CHPOutputs.lifecycle&#95;fuel&#95;cost&#95;after&#95;tax&#95;bau
* - CHP.lifecycle&#95;standby&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Present value of all CHP standby charges, after tax.
  - reoptjl/models.py&#58;CHPOutputs.lifecycle&#95;standby&#95;cost&#95;after&#95;tax
* - CHP.lifecycle&#95;standby&#95;cost&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Present value of all CHP standby charges for the existing CHP system in BAU, after tax.
  - reoptjl/models.py&#58;CHPOutputs.lifecycle&#95;standby&#95;cost&#95;after&#95;tax&#95;bau
* - CHP.name
  - TextField
  - unknown
  - CHP description for distinguishing between multiple CHP models
  - reoptjl/models.py&#58;CHPOutputs.name
* - CHP.pwf&#95;fuel
  - FloatField
  - unknown
  - Present worth factor for the CHP fuel cost&#58; the annuity over the analysis period at the CHP fuel cost escalation rate and the offtaker discount rate. With fuel2&#95;switch&#95;start&#95;year it covers only the years before the switch &#91;&#45;&#93;
  - reoptjl/models.py&#58;CHPOutputs.pwf&#95;fuel
* - CHP.pwf&#95;fuel2
  - FloatField
  - unknown
  - Present worth factor for the CHP fuel2 cost&#58; the annuity over the analysis period at the fuel2 cost escalation rate and the offtaker discount rate. Only for dual&#45;fuel CHP. With fuel2&#95;switch&#95;start&#95;year it covers only the years from the switch on, 0.0 if that is beyond the analysis period &#91;&#45;&#93;
  - reoptjl/models.py&#58;CHPOutputs.pwf&#95;fuel2
* - CHP.size&#95;kw
  - FloatField
  - kW
  - Power capacity size of the CHP system &#91;kW&#93;
  - reoptjl/models.py&#58;CHPOutputs.size&#95;kw
* - CHP.size&#95;kw&#95;bau
  - FloatField
  - unknown
  - Power capacity size of the existing CHP system in BAU &#91;kW&#93;
  - reoptjl/models.py&#58;CHPOutputs.size&#95;kw&#95;bau
* - CHP.size&#95;supplemental&#95;firing&#95;mmbtu&#95;per&#95;hour
  - FloatField
  - unknown
  - Incremental thermal capacity of the CHP supplementary firing system &#91;MMBtu/hr&#93;
  - reoptjl/models.py&#58;CHPOutputs.size&#95;supplemental&#95;firing&#95;mmbtu&#95;per&#95;hour
* - CHP.size&#95;supplementary&#95;firing&#95;ratio
  - FloatField
  - unknown
  - Ratio of total fired thermal capacity &#40;unfired &#43; supplementary firing&#41; to unfired CHP thermal capacity at full load &#91;&#45;&#93;
  - reoptjl/models.py&#58;CHPOutputs.size&#95;supplementary&#95;firing&#95;ratio
* - CHP.thermal&#95;curtailed&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Thermal power wasted/unused/vented time&#45;series array &#91;MMBtu/hr&#93;
  - reoptjl/models.py&#58;CHPOutputs.thermal&#95;curtailed&#95;series&#95;mmbtu&#95;per&#95;hour
* - CHP.thermal&#95;production&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - No description is declared in v3 metadata.
  - reoptjl/models.py&#58;CHPOutputs.thermal&#95;production&#95;series&#95;mmbtu&#95;per&#95;hour
* - CHP.thermal&#95;to&#95;absorption&#95;chiller&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Thermal power to absorption chiller time&#45;series array &#91;MMBtu/hr&#93;
  - reoptjl/models.py&#58;CHPOutputs.thermal&#95;to&#95;absorption&#95;chiller&#95;series&#95;mmbtu&#95;per&#95;hour
* - CHP.thermal&#95;to&#95;dhw&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - No description is declared in v3 metadata.
  - reoptjl/models.py&#58;CHPOutputs.thermal&#95;to&#95;dhw&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
* - CHP.thermal&#95;to&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Thermal power to serve the heating load time&#45;series array &#91;MMBtu/hr&#93;
  - reoptjl/models.py&#58;CHPOutputs.thermal&#95;to&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
* - CHP.thermal&#95;to&#95;process&#95;heat&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - No description is declared in v3 metadata.
  - reoptjl/models.py&#58;CHPOutputs.thermal&#95;to&#95;process&#95;heat&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
* - CHP.thermal&#95;to&#95;space&#95;heating&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - No description is declared in v3 metadata.
  - reoptjl/models.py&#58;CHPOutputs.thermal&#95;to&#95;space&#95;heating&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
* - CHP.thermal&#95;to&#95;steamturbine&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Thermal power to steam turbine time&#45;series array &#91;MMBtu/hr&#93;
  - reoptjl/models.py&#58;CHPOutputs.thermal&#95;to&#95;steamturbine&#95;series&#95;mmbtu&#95;per&#95;hour
* - CHP.thermal&#95;to&#95;storage&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Thermal power to TES time&#45;series array &#91;MMBtu/hr&#93;
  - reoptjl/models.py&#58;CHPOutputs.thermal&#95;to&#95;storage&#95;series&#95;mmbtu&#95;per&#95;hour
* - CHP.year&#95;one&#95;fuel2&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Cost of fuel2 consumed by the CHP system in year one, after tax &#91;&#36;&#93;. Only for dual&#45;fuel CHP. year&#95;one&#95;fuel&#95;cost&#95;after&#95;tax is the combined fuel and fuel2 total. With fuel2&#95;switch&#95;start&#95;year, fuel2 is not used in year one, so this is the hypothetical year&#45;one cost of fuel2 &#40;its input price applied to the year&#45;one dispatch&#41; and year&#95;one&#95;fuel&#95;cost&#95;after&#95;tax is fuel only
  - reoptjl/models.py&#58;CHPOutputs.year&#95;one&#95;fuel2&#95;cost&#95;after&#95;tax
* - CHP.year&#95;one&#95;fuel2&#95;cost&#95;before&#95;tax
  - FloatField
  - unknown
  - Cost of fuel2 consumed by the CHP system in year one &#91;&#36;&#93;. Only for dual&#45;fuel CHP. year&#95;one&#95;fuel&#95;cost&#95;before&#95;tax is the combined fuel and fuel2 total. With fuel2&#95;switch&#95;start&#95;year, fuel2 is not used in year one, so this is the hypothetical year&#45;one cost of fuel2 &#40;its input price applied to the year&#45;one dispatch&#41; and year&#95;one&#95;fuel&#95;cost&#95;before&#95;tax is fuel only
  - reoptjl/models.py&#58;CHPOutputs.year&#95;one&#95;fuel2&#95;cost&#95;before&#95;tax
* - CHP.year&#95;one&#95;fuel&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Cost of fuel consumed by the CHP system in year one, after tax &#91;&#36;&#93;
  - reoptjl/models.py&#58;CHPOutputs.year&#95;one&#95;fuel&#95;cost&#95;after&#95;tax
* - CHP.year&#95;one&#95;fuel&#95;cost&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Cost of fuel consumed by the existing CHP system in year one in BAU, after tax &#91;&#36;&#93;
  - reoptjl/models.py&#58;CHPOutputs.year&#95;one&#95;fuel&#95;cost&#95;after&#95;tax&#95;bau
* - CHP.year&#95;one&#95;fuel&#95;cost&#95;before&#95;tax
  - FloatField
  - unknown
  - Cost of fuel consumed by the CHP system in year one &#91;&#36;&#93;
  - reoptjl/models.py&#58;CHPOutputs.year&#95;one&#95;fuel&#95;cost&#95;before&#95;tax
* - CHP.year&#95;one&#95;fuel&#95;cost&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - Cost of fuel consumed by the existing CHP system in year one in BAU &#91;&#36;&#93;
  - reoptjl/models.py&#58;CHPOutputs.year&#95;one&#95;fuel&#95;cost&#95;before&#95;tax&#95;bau
* - CHP.year&#95;one&#95;standby&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - CHP standby charges in year one, after tax &#91;&#36;&#93;
  - reoptjl/models.py&#58;CHPOutputs.year&#95;one&#95;standby&#95;cost&#95;after&#95;tax
* - CHP.year&#95;one&#95;standby&#95;cost&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - CHP standby charges in year one for the existing CHP system in BAU, after tax &#91;&#36;&#93;
  - reoptjl/models.py&#58;CHPOutputs.year&#95;one&#95;standby&#95;cost&#95;after&#95;tax&#95;bau
* - CHP.year&#95;one&#95;standby&#95;cost&#95;before&#95;tax
  - FloatField
  - unknown
  - CHP standby charges in year one &#91;&#36;&#93;
  - reoptjl/models.py&#58;CHPOutputs.year&#95;one&#95;standby&#95;cost&#95;before&#95;tax
* - CHP.year&#95;one&#95;standby&#95;cost&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - CHP standby charges in year one for the existing CHP system in BAU &#91;&#36;&#93;
  - reoptjl/models.py&#58;CHPOutputs.year&#95;one&#95;standby&#95;cost&#95;before&#95;tax&#95;bau
```
