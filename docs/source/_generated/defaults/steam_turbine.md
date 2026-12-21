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
* - SteamTurbine.can&#95;curtail
  - BooleanField
  - unitless
  - True/False for if technology has the ability to curtail energy production.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;SteamTurbineInputs.can&#95;curtail
* - SteamTurbine.can&#95;export&#95;beyond&#95;nem&#95;limit
  - BooleanField
  - unitless
  - True/False for if technology can export energy beyond the annual site load &#40;and be compensated for that energy at the export&#95;rate&#95;beyond&#95;net&#95;metering&#95;limit&#41;.Note that if off&#45;grid is true, can&#95;export&#95;beyond&#95;nem&#95;limit is always set to False.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;SteamTurbineInputs.can&#95;export&#95;beyond&#95;nem&#95;limit
* - SteamTurbine.can&#95;net&#95;meter
  - BooleanField
  - unitless
  - True/False for if technology has option to participate in net metering agreement with utility. Note that a technology can only participate in either net metering or wholesale rates &#40;not both&#41;.Note that if off&#45;grid is true, net metering is always set to False.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;SteamTurbineInputs.can&#95;net&#95;meter
* - SteamTurbine.can&#95;serve&#95;dhw
  - BooleanField
  - unitless
  - Boolean indicator if steam turbine can serve space heating load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;SteamTurbineInputs.can&#95;serve&#95;dhw
* - SteamTurbine.can&#95;serve&#95;process&#95;heat
  - BooleanField
  - unitless
  - Boolean indicator if steam turbine can serve process heat load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;SteamTurbineInputs.can&#95;serve&#95;process&#95;heat
* - SteamTurbine.can&#95;serve&#95;space&#95;heating
  - BooleanField
  - unitless
  - Boolean indicator if steam turbine can serve space heating load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;SteamTurbineInputs.can&#95;serve&#95;space&#95;heating
* - SteamTurbine.can&#95;wholesale
  - BooleanField
  - unitless
  - True/False for if technology has option to export energy that is compensated at the wholesale&#95;rate. Note that a technology can only participate in either net metering or wholesale rates &#40;not both&#41;.Note that if off&#45;grid is true, can&#95;wholesale is always set to False.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;SteamTurbineInputs.can&#95;wholesale
* - SteamTurbine.electric&#95;produced&#95;to&#95;thermal&#95;consumed&#95;ratio
  - FloatField
  - unknown
  - Simplified input as alternative to detailed calculations from inlet and outlet steam conditions
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; steam&#45;turbine&#45;federal&#45;explicit&#45;class.
  - reoptjl/models.py&#58;SteamTurbineInputs.electric&#95;produced&#95;to&#95;thermal&#95;consumed&#95;ratio
* - SteamTurbine.gearbox&#95;generator&#95;efficiency
  - FloatField
  - unknown
  - Combined gearbox &#40;if applicable&#41; and electric motor/generator efficiency
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.SteamTurbine
  - reoptjl/models.py&#58;SteamTurbineInputs.gearbox&#95;generator&#95;efficiency
* - SteamTurbine.inlet&#95;steam&#95;pressure&#95;psig
  - FloatField
  - unknown
  - Inlet steam pressure to the steam turbine
  - Not declared
  - maximum&#58; 5000.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.SteamTurbine
  - reoptjl/models.py&#58;SteamTurbineInputs.inlet&#95;steam&#95;pressure&#95;psig
* - SteamTurbine.inlet&#95;steam&#95;superheat&#95;degF
  - FloatField
  - unknown
  - Alternative input to inlet steam temperature, this is the superheat amount &#40;delta from T&#95;saturation&#41; to the steam turbine
  - 0.0
  - maximum&#58; 700.0, minimum&#58; 0.0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;SteamTurbineInputs.inlet&#95;steam&#95;superheat&#95;degF
* - SteamTurbine.inlet&#95;steam&#95;temperature&#95;degF
  - FloatField
  - unknown
  - Inlet steam temperature to the steam turbine
  - Not declared
  - maximum&#58; 1300.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; steam&#45;turbine&#45;federal&#45;explicit&#45;class.
  - reoptjl/models.py&#58;SteamTurbineInputs.inlet&#95;steam&#95;temperature&#95;degF
* - SteamTurbine.installed&#95;cost&#95;per&#95;kw
  - FloatField
  - unknown
  - Installed steam turbine cost in &#36;/kW
  - Not declared
  - maximum&#58; 100000.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.SteamTurbine
  - reoptjl/models.py&#58;SteamTurbineInputs.installed&#95;cost&#95;per&#95;kw
* - SteamTurbine.is&#95;condensing
  - BooleanField
  - unitless
  - Steam turbine type, if it is a condensing turbine which produces no useful thermal &#40;max electric output&#41;
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;SteamTurbineInputs.is&#95;condensing
* - SteamTurbine.isentropic&#95;efficiency
  - FloatField
  - unknown
  - Steam turbine isentropic efficiency &#45; uses inlet T/P and outlet T/P/X to get power out
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.SteamTurbine
  - reoptjl/models.py&#58;SteamTurbineInputs.isentropic&#95;efficiency
* - SteamTurbine.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.SteamTurbine
  - reoptjl/models.py&#58;SteamTurbineInputs.macrs&#95;bonus&#95;fraction
* - SteamTurbine.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - No value assigned at this stage.
  - Calculated by REopt.SteamTurbine
  - reoptjl/models.py&#58;SteamTurbineInputs.macrs&#95;option&#95;years
* - SteamTurbine.max&#95;kw
  - FloatField
  - unknown
  - Maximum steam turbine size constraint for optimization
  - 100000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 100000000.0
  - 1000000000.0
  - reoptjl/models.py&#58;SteamTurbineInputs.max&#95;kw
* - SteamTurbine.min&#95;kw
  - FloatField
  - unknown
  - Minimum steam turbine size constraint for optimization
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;SteamTurbineInputs.min&#95;kw
* - SteamTurbine.net&#95;to&#95;gross&#95;electric&#95;ratio
  - FloatField
  - unknown
  - Efficiency factor to account for auxiliary loads such as pumps, controls, lights, etc
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.SteamTurbine
  - reoptjl/models.py&#58;SteamTurbineInputs.net&#95;to&#95;gross&#95;electric&#95;ratio
* - SteamTurbine.om&#95;cost&#95;per&#95;kw
  - FloatField
  - unknown
  - Annual steam turbine fixed operations and maintenance costs in &#36;/kW
  - 0.0
  - maximum&#58; 5000.0, minimum&#58; 0.0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;SteamTurbineInputs.om&#95;cost&#95;per&#95;kw
* - SteamTurbine.om&#95;cost&#95;per&#95;kwh
  - FloatField
  - unknown
  - Steam turbine per unit production &#40;variable&#41; operations and maintenance costs in &#36;/kWh
  - Not declared
  - maximum&#58; 100.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.SteamTurbine
  - reoptjl/models.py&#58;SteamTurbineInputs.om&#95;cost&#95;per&#95;kwh
* - SteamTurbine.outlet&#95;steam&#95;min&#95;vapor&#95;fraction
  - FloatField
  - unknown
  - Minimum practical vapor fraction of steam at the exit of the steam turbine
  - 0.8
  - maximum&#58; 1.0, minimum&#58; 0.0
  - 0.8
  - 0.8
  - reoptjl/models.py&#58;SteamTurbineInputs.outlet&#95;steam&#95;min&#95;vapor&#95;fraction
* - SteamTurbine.outlet&#95;steam&#95;pressure&#95;psig
  - FloatField
  - unknown
  - Outlet steam pressure from the steam turbine &#40;to the condenser or heat recovery unit&#41;
  - Not declared
  - maximum&#58; 1000.0, minimum&#58; &#45;14.7
  - No value assigned at this stage.
  - Calculated by REopt.SteamTurbine
  - reoptjl/models.py&#58;SteamTurbineInputs.outlet&#95;steam&#95;pressure&#95;psig
* - SteamTurbine.size&#95;class
  - IntegerField
  - unknown
  - Steam turbine size class for using appropriate default inputs
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - No value assigned at this stage.
  - Calculated by REopt.SteamTurbine
  - reoptjl/models.py&#58;SteamTurbineInputs.size&#95;class
* - SteamTurbine.thermal&#95;produced&#95;to&#95;thermal&#95;consumed&#95;ratio
  - FloatField
  - unknown
  - Simplified input as alternative to detailed calculations from condensing outlet steam
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; steam&#45;turbine&#45;federal&#45;explicit&#45;class.
  - reoptjl/models.py&#58;SteamTurbineInputs.thermal&#95;produced&#95;to&#95;thermal&#95;consumed&#95;ratio
```

### Reviewed API and standalone Julia differences

```{list-table}
:header-rows: 1

* - Field
  - Effective API
  - Standalone Julia
  - Context
  - Evidence
* - SteamTurbine.max&#95;kw
  - 100000000.0
  - 1000000000.0
  - Omitted input
  - thermal&#45;storage&#45;turbine&#45;omitted; steam&#45;turbine&#45;no&#45;boiler&#45;load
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
* - SteamTurbine.installed&#95;cost&#95;per&#95;kw
  - Installed cost omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - thermal&#45;storage&#45;turbine&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - SteamTurbine.installed&#95;cost&#95;per&#95;kw
  - Installed cost supplied explicitly
  - In the worker payload for Julia
  - 1,200 USD/kW
  - thermal&#45;storage&#45;turbine&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```
