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
* - CHP.can&#95;curtail
  - BooleanField
  - unitless
  - True/False for if technology has the ability to curtail energy production.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;CHPInputs.can&#95;curtail
* - CHP.can&#95;export&#95;beyond&#95;nem&#95;limit
  - BooleanField
  - unitless
  - True/False for if technology can export energy beyond the annual site load &#40;and be compensated for that energy at the export&#95;rate&#95;beyond&#95;net&#95;metering&#95;limit&#41;.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;CHPInputs.can&#95;export&#95;beyond&#95;nem&#95;limit
* - CHP.can&#95;net&#95;meter
  - BooleanField
  - unitless
  - True/False for if technology has option to participate in net metering agreement with utility. Note that a technology can only participate in either net metering or wholesale rates &#40;not both&#41;.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;CHPInputs.can&#95;net&#95;meter
* - CHP.can&#95;serve&#95;dhw
  - BooleanField
  - unitless
  - Boolean indicator if CHP can serve hot water load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;CHPInputs.can&#95;serve&#95;dhw
* - CHP.can&#95;serve&#95;process&#95;heat
  - BooleanField
  - unitless
  - Boolean indicator if CHP can serve process heat load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;CHPInputs.can&#95;serve&#95;process&#95;heat
* - CHP.can&#95;serve&#95;space&#95;heating
  - BooleanField
  - unitless
  - Boolean indicator if CHP can serve space heating load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;CHPInputs.can&#95;serve&#95;space&#95;heating
* - CHP.can&#95;supply&#95;steam&#95;turbine
  - BooleanField
  - unitless
  - Boolean indicator if CHP can supply steam to the steam turbine for electric production
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;CHPInputs.can&#95;supply&#95;steam&#95;turbine
* - CHP.can&#95;wholesale
  - BooleanField
  - unitless
  - True/False for if technology has option to export energy that is compensated at the wholesale&#95;rate. Note that a technology can only participate in either net metering or wholesale rates &#40;not both&#41;.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;CHPInputs.can&#95;wholesale
* - CHP.cooling&#95;thermal&#95;factor
  - FloatField
  - unknown
  - Knockdown factor on absorption chiller COP based on the CHP prime&#95;mover not being able to produce as high of temp/pressure hot water/steam
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.01
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.cooling&#95;thermal&#95;factor
* - CHP.electric&#95;efficiency&#95;full&#95;load
  - FloatField
  - unknown
  - Electric efficiency of CHP prime&#45;mover at full&#45;load, HHV&#45;basis
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.electric&#95;efficiency&#95;full&#95;load
* - CHP.electric&#95;efficiency&#95;half&#95;load
  - FloatField
  - unknown
  - Electric efficiency of CHP prime&#45;mover at half&#45;load, HHV&#45;basis
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.electric&#95;efficiency&#95;half&#95;load
* - CHP.emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of CO2 emitted per MMBTU of CHP fuel burned. Default depends on fuel type. Required if fuel&#95;type is custom.
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;CHP.fuel&#95;type&#41;
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;mmbtu
* - CHP.emissions&#95;factor&#95;lb&#95;NOx&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of NOx emitted per MMBTU of CHP fuel burned. Default depends on fuel type. Required if fuel&#95;type is custom.
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;CHP.fuel&#95;type&#41;
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.emissions&#95;factor&#95;lb&#95;NOx&#95;per&#95;mmbtu
* - CHP.emissions&#95;factor&#95;lb&#95;PM25&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of PM2.5 emitted per MMBTU of CHP fuel burned. Default depends on fuel type. Required if fuel&#95;type is custom.
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;CHP.fuel&#95;type&#41;
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.emissions&#95;factor&#95;lb&#95;PM25&#95;per&#95;mmbtu
* - CHP.emissions&#95;factor&#95;lb&#95;SO2&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of SO2 emitted per MMBTU of CHP fuel burned. Default depends on fuel type. Required if fuel&#95;type is custom.
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;CHP.fuel&#95;type&#41;
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.emissions&#95;factor&#95;lb&#95;SO2&#95;per&#95;mmbtu
* - CHP.existing&#95;kw
  - FloatField
  - unknown
  - Existing CHP electric capacity &#40;based on rated electric power&#41;
  - 0
  - maximum&#58; 100000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;CHPInputs.existing&#95;kw
* - CHP.federal&#95;itc&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs that are credited towards federal taxes
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.federal&#95;itc&#95;fraction
* - CHP.federal&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - Federal rebates based on installed capacity
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;CHPInputs.federal&#95;rebate&#95;per&#95;kw
* - CHP.follow&#95;electrical&#95;load
  - BooleanField
  - unitless
  - Boolean indicator if CHP follows the electrical load by running at capacity or meeting the load only
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;CHPInputs.follow&#95;electrical&#95;load
* - CHP.follow&#95;heating&#95;load
  - BooleanField
  - unitless
  - Boolean indicator if CHP follows the heating load by running at capacity or meeting the load only
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;CHPInputs.follow&#95;heating&#95;load
* - CHP.fuel2&#95;cost&#95;escalation&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Annual nominal escalation rate of fuel2&#95;cost&#95;per&#95;mmbtu, as a decimal, applied from year 1. Use a low or negative value to represent an expected price decline. Defaults to fuel&#95;cost&#95;escalation&#95;rate&#95;fraction if provided, otherwise Financial.chp&#95;fuel&#95;cost&#95;escalation&#95;rate&#95;fraction. Required if fuel2&#95;type is custom.
  - Not declared
  - maximum&#58; 1.0, minimum&#58; &#45;1.0
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;CHPInputs.fuel2&#95;cost&#95;escalation&#95;rate&#95;fraction
* - CHP.fuel2&#95;cost&#95;per&#95;mmbtu
  - ArrayField
  - USD/MMBtu
  - Cost of fuel2&#95;type in today's dollars. Required if fuel2&#95;type is provided. Like fuel&#95;cost&#95;per&#95;mmbtu, it can be a scalar, a list of 12 monthly values, or a time series of values for every time step, and it escalates from year 1 at fuel2&#95;cost&#95;escalation&#95;rate&#95;fraction, including before any fuel2&#95;switch&#95;start&#95;year.
  - &#91;&#93;
  - minimum&#58; 0
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;CHPInputs.fuel2&#95;cost&#95;per&#95;mmbtu
* - CHP.fuel2&#95;emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of CO2 emitted per MMBTU of CHP fuel2&#95;type burned. Default depends on fuel2&#95;type. Required if fuel2&#95;type is custom.
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;CHP.fuel2&#95;type&#41;
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.fuel2&#95;emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;mmbtu
* - CHP.fuel2&#95;emissions&#95;factor&#95;lb&#95;NOx&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of NOx emitted per MMBTU of CHP fuel2&#95;type burned. Default depends on fuel2&#95;type. Required if fuel2&#95;type is custom.
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;CHP.fuel2&#95;type&#41;
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.fuel2&#95;emissions&#95;factor&#95;lb&#95;NOx&#95;per&#95;mmbtu
* - CHP.fuel2&#95;emissions&#95;factor&#95;lb&#95;PM25&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of PM2.5 emitted per MMBTU of CHP fuel2&#95;type burned. Default depends on fuel2&#95;type. Required if fuel2&#95;type is custom.
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;CHP.fuel2&#95;type&#41;
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.fuel2&#95;emissions&#95;factor&#95;lb&#95;PM25&#95;per&#95;mmbtu
* - CHP.fuel2&#95;emissions&#95;factor&#95;lb&#95;SO2&#95;per&#95;mmbtu
  - FloatField
  - unknown
  - Pounds of SO2 emitted per MMBTU of CHP fuel2&#95;type burned. Default depends on fuel2&#95;type. Required if fuel2&#95;type is custom.
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;CHP.fuel2&#95;type&#41;
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.fuel2&#95;emissions&#95;factor&#95;lb&#95;SO2&#95;per&#95;mmbtu
* - CHP.fuel2&#95;renewable&#95;energy&#95;fraction
  - FloatField
  - unknown
  - Fraction of the CHP fuel2&#95;type considered renewable. Default depends on fuel2&#95;type &#40;1.0 for landfill&#95;bio&#95;gas, otherwise 0.0&#41;.
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;CHP.fuel2&#95;type&#41;
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.fuel2&#95;renewable&#95;energy&#95;fraction
* - CHP.fuel2&#95;switch&#95;start&#95;year
  - IntegerField
  - unknown
  - First year &#40;1 = year 1 of the analysis period&#41; in which fuel2&#95;type is used instead of fuel&#95;type, through the end of the analysis period. fuel&#95;type is used in the preceding years. Requires fuel2&#95;type and fuel2&#95;cost&#95;per&#95;mmbtu. Cannot be combined with fuel&#95;max&#95;period.
  - Not declared
  - maximum&#58; 75, minimum&#58; 1
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;CHPInputs.fuel2&#95;switch&#95;start&#95;year
* - CHP.fuel2&#95;type
  - TextField
  - unknown
  - Second CHP fuel type, one of natural&#95;gas, landfill&#95;bio&#95;gas, propane, diesel&#95;oil, custom. Providing fuel2&#95;type indicates that dual fuel is modeled and requires fuel2&#95;cost&#95;per&#95;mmbtu; if any other fuel2 input is provided without fuel2&#95;type it defaults to natural&#95;gas &#40;same as fuel&#95;type&#41;. If custom, fuel2&#95;cost&#95;escalation&#95;rate&#95;fraction and all fuel2&#95;emissions&#95;factor&#95;lb&#95;&#42;&#95;per&#95;mmbtu inputs are required. If provided with fuel&#95;max&#95;period, fuel2&#95;type supplies the fuel needed above the fuel&#95;type limit; otherwise fuel&#95;max&#95;mmbtu&#95;per&#95;period simply caps the CHP fuel burn.
  - Not declared
  - Not declared
  - Calculated by CHPInputs.clean
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.fuel2&#95;type
* - CHP.fuel&#95;cost&#95;escalation&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Annual nominal chp fuel cost escalation rate, as a decimal. Required if fuel&#95;type is custom.
  - Not declared
  - maximum&#58; 1.0, minimum&#58; &#45;1.0
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;CHPInputs.fuel&#95;cost&#95;escalation&#95;rate&#95;fraction
* - CHP.fuel&#95;cost&#95;per&#95;mmbtu
  - ArrayField
  - unknown
  - The &#96;fuel&#95;cost&#95;per&#95;mmbtu&#96; is a required input and can be a scalar, a list of 12 monthly values, or a time series of values for every time step.
  - &#91;&#93;
  - minimum&#58; 0
  - Required in the applicable context.
  - Transformed input; no standalone default asserted. Evidence&#58; chp&#45;constructor&#45;cooling&#45;sizing&#45;enabled.
  - reoptjl/models.py&#58;CHPInputs.fuel&#95;cost&#95;per&#95;mmbtu
* - CHP.fuel&#95;max&#95;mmbtu&#95;per&#95;period
  - FloatField
  - unknown
  - Maximum fuel&#95;type consumption &#91;MMBtu&#93; within each fuel&#95;max&#95;period. Must be provided together with fuel&#95;max&#95;period. If fuel2&#95;type is provided, fuel2&#95;type supplies the fuel needed above this limit; otherwise this is a hard cap on the CHP fuel burn.
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;CHPInputs.fuel&#95;max&#95;mmbtu&#95;per&#95;period
* - CHP.fuel&#95;max&#95;period
  - TextField
  - unknown
  - Period over which fuel&#95;max&#95;mmbtu&#95;per&#95;period applies, one of hour, day, week, month. Must be provided together with fuel&#95;max&#95;mmbtu&#95;per&#95;period. 'hour' limits the fuel burn rate in every time step; 'day', 'week' and 'month' limit the total fuel burned within each period. Cannot be combined with fuel2&#95;switch&#95;start&#95;year.
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;CHPInputs.fuel&#95;max&#95;period
* - CHP.fuel&#95;renewable&#95;energy&#95;fraction
  - FloatField
  - unknown
  - Fraction of the CHP fuel considered renewable. Default depends on fuel type &#40;1.0 for landfill&#95;bio&#95;gas, otherwise 0.0&#41;.
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - Lookup&#58; FUEL&#95;DEFAULTS &#40;CHP.fuel&#95;type&#41;
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.fuel&#95;renewable&#95;energy&#95;fraction
* - CHP.fuel&#95;type
  - TextField
  - unknown
  - Existing CHP fuel type, one of natural&#95;gas, landfill&#95;bio&#95;gas, propane, diesel&#95;oil, custom. If custom, fuel&#95;cost&#95;escalation&#95;rate&#95;fraction and all emissions&#95;factor&#95;lb&#95;&#42;&#95;per&#95;mmbtu inputs are required.
  - "natural&#95;gas"
  - Not declared
  - "natural&#95;gas"
  - "natural&#95;gas"
  - reoptjl/models.py&#58;CHPInputs.fuel&#95;type
* - CHP.include&#95;cooling&#95;in&#95;chp&#95;size
  - BooleanField
  - unitless
  - Boolean indicator if cooling load &#40;via absorption chiller&#41; is included in the heuristic CHP sizing calculation along with heating loads
  - false
  - Not declared
  - false
  - Transformed input; no standalone default asserted. Evidence&#58; chp&#45;constructor&#45;cooling&#45;sizing&#45;disabled, chp&#45;constructor&#45;cooling&#45;sizing&#45;enabled.
  - reoptjl/models.py&#58;CHPInputs.include&#95;cooling&#95;in&#95;chp&#95;size
* - CHP.installed&#95;cost&#95;per&#95;kw
  - ArrayField
  - unknown
  - Installed cost in &#36;/kW
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.installed&#95;cost&#95;per&#95;kw
* - CHP.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.macrs&#95;bonus&#95;fraction
* - CHP.macrs&#95;itc&#95;reduction
  - FloatField
  - unknown
  - Percent of the ITC value by which depreciable basis is reduced
  - 0.5
  - maximum&#58; 1, minimum&#58; 0
  - 0.5
  - 0.5
  - reoptjl/models.py&#58;CHPInputs.macrs&#95;itc&#95;reduction
* - CHP.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.macrs&#95;option&#95;years
* - CHP.max&#95;kw
  - FloatField
  - unknown
  - Maximum new CHP size &#40;in kWe&#41; constraint for optimization &#40;upper bound on additional capacity beyond existing&#95;kw&#41;. Set to zero to disable CHP
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.max&#95;kw
* - CHP.min&#95;allowable&#95;kw
  - FloatField
  - unknown
  - Minimum nonzero CHP size &#40;in kWe&#41; &#40;i.e. it is possible to select no CHP system&#41;
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.min&#95;allowable&#95;kw
* - CHP.min&#95;kw
  - FloatField
  - unknown
  - Minimum new CHP size constraint for optimization &#40;lower bound on additional capacity beyond existing&#95;kw&#41;.
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;CHPInputs.min&#95;kw
* - CHP.min&#95;turn&#95;down&#95;fraction
  - FloatField
  - unknown
  - Minimum CHP loading in fraction of capacity &#40;size&#95;kw&#41;.
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.min&#95;turn&#95;down&#95;fraction
* - CHP.months&#95;serving&#95;absorption&#95;chiller&#95;only
  - ArrayField
  - unknown
  - Months of the year in which the CHP only serves the absorption chiller load, only used if serve&#95;absorption&#95;chiller&#95;only is True
  - &#91;&#93;
  - maximum&#58; 12, minimum&#58; 1
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.months&#95;serving&#95;absorption&#95;chiller&#95;only
* - CHP.name
  - TextField
  - unknown
  - CHP description for distinguishing between multiple CHP models
  - "CHP"
  - Not declared
  - "CHP"
  - "CHP"
  - reoptjl/models.py&#58;CHPInputs.name
* - CHP.om&#95;cost&#95;per&#95;hr&#95;per&#95;kw&#95;rated
  - FloatField
  - unknown
  - CHP system per&#45;operating&#45;hour &#40;variable&#41; operations and maintenance costs in &#36;/hr&#45;kW
  - 0.0
  - maximum&#58; 1000.0, minimum&#58; 0.0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;CHPInputs.om&#95;cost&#95;per&#95;hr&#95;per&#95;kw&#95;rated
* - CHP.om&#95;cost&#95;per&#95;kw
  - FloatField
  - unknown
  - Annual CHP fixed operations and maintenance costs in &#36;/kW
  - 0.0
  - maximum&#58; 1000.0, minimum&#58; 0.0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;CHPInputs.om&#95;cost&#95;per&#95;kw
* - CHP.om&#95;cost&#95;per&#95;kwh
  - FloatField
  - unknown
  - CHP per unit production &#40;variable&#41; operations and maintenance costs in &#36;/kWh
  - Not declared
  - maximum&#58; 1000.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.om&#95;cost&#95;per&#95;kwh
* - CHP.operating&#95;reserve&#95;required&#95;fraction
  - FloatField
  - unknown
  - Only applicable when off&#95;grid&#95;flag=True. Required operating reserves applied to each timestep as a fraction of CHP generation serving load in that timestep.
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - Settings.off&#95;grid&#95;flag = false&#58; 0.0; Settings.off&#95;grid&#95;flag = true&#58; 0.0
  - 0.0
  - reoptjl/models.py&#58;CHPInputs.operating&#95;reserve&#95;required&#95;fraction
* - CHP.prime&#95;mover
  - TextField
  - unknown
  - CHP prime mover, one of recip&#95;engine, micro&#95;turbine, combustion&#95;turbine, fuel&#95;cell
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;CHPInputs.prime&#95;mover
* - CHP.production&#95;factor&#95;series
  - ArrayField
  - unknown
  - Optional user&#45;defined production factors. Must be normalized to units of kW&#45;AC/kW&#45;AC nameplate, representing the AC power &#40;kW&#41; output per 1 kW&#45;AC of CHP capacity in each time step. The series must be one year &#40;January through December&#41; of hourly, 30&#45;minute, or 15&#45;minute data.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;CHPInputs.production&#95;factor&#95;series
* - CHP.production&#95;incentive&#95;max&#95;benefit
  - FloatField
  - unknown
  - Maximum annual value in present terms of production&#45;based incentives
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000000.0
  - 1000000000.0
  - reoptjl/models.py&#58;CHPInputs.production&#95;incentive&#95;max&#95;benefit
* - CHP.production&#95;incentive&#95;max&#95;kw
  - FloatField
  - unknown
  - Maximum system size eligible for production&#45;based incentive
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 1000000000.0
  - reoptjl/models.py&#58;CHPInputs.production&#95;incentive&#95;max&#95;kw
* - CHP.production&#95;incentive&#95;per&#95;kwh
  - FloatField
  - unknown
  - Production&#45;based incentive value
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;CHPInputs.production&#95;incentive&#95;per&#95;kwh
* - CHP.production&#95;incentive&#95;years
  - IntegerField
  - unknown
  - Duration of production&#45;based incentives from installation date
  - 0
  - maximum&#58; 100, minimum&#58; 0
  - 0
  - 0
  - reoptjl/models.py&#58;CHPInputs.production&#95;incentive&#95;years
* - CHP.ramp&#95;rate&#95;fraction&#95;per&#95;hour
  - FloatField
  - unknown
  - Maximum rate of change in electric production per hour as a fraction of size&#95;kw &#91;kW/size&#95;kw/hour&#93;.
  - 1.0
  - maximum&#58; 1000.0, minimum&#58; 0.0
  - 1.0
  - 1.0
  - reoptjl/models.py&#58;CHPInputs.ramp&#95;rate&#95;fraction&#95;per&#95;hour
* - CHP.reduces&#95;demand&#95;charges
  - BooleanField
  - unitless
  - Boolean indicator if CHP reduces demand charges
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;CHPInputs.reduces&#95;demand&#95;charges
* - CHP.serve&#95;absorption&#95;chiller&#95;only
  - BooleanField
  - unitless
  - Boolean indicator if CHP produced heat either serves absorption chiller or sends it to waste
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;CHPInputs.serve&#95;absorption&#95;chiller&#95;only
* - CHP.size&#95;class
  - IntegerField
  - unknown
  - CHP size class. Must be an integer value between 0 and 7
  - Not declared
  - maximum&#58; 7, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.size&#95;class
* - CHP.standby&#95;rate&#95;per&#95;kw&#95;per&#95;month
  - FloatField
  - unknown
  - Standby rate charged to CHP based on CHP electric power size
  - 0
  - maximum&#58; 1000, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;CHPInputs.standby&#95;rate&#95;per&#95;kw&#95;per&#95;month
* - CHP.state&#95;ibi&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs offset by state incentives
  - 0
  - maximum&#58; 1, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;CHPInputs.state&#95;ibi&#95;fraction
* - CHP.state&#95;ibi&#95;max
  - FloatField
  - unknown
  - Maximum dollar value of state percentage&#45;based capital cost incentive
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;CHPInputs.state&#95;ibi&#95;max
* - CHP.state&#95;rebate&#95;max
  - FloatField
  - unknown
  - Maximum state rebate
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;CHPInputs.state&#95;rebate&#95;max
* - CHP.state&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - State rebate based on installed capacity
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;CHPInputs.state&#95;rebate&#95;per&#95;kw
* - CHP.supplementary&#95;firing&#95;efficiency
  - FloatField
  - unknown
  - Thermal efficiency of the incremental steam production from supplementary firing. Relevant only for combustion&#95;turbine prime&#95;mover
  - 0.92
  - maximum&#58; 1.0, minimum&#58; 0.0
  - 0.92
  - 0.92
  - reoptjl/models.py&#58;CHPInputs.supplementary&#95;firing&#95;efficiency
* - CHP.supplementary&#95;firing&#95;installed&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hour
  - FloatField
  - unknown
  - Installed CHP supplementary firing system cost in &#36;/MMBtu/hr of incremental thermal capacity
  - 20000.0
  - maximum&#58; 10000000.0, minimum&#58; 0.0
  - 20000.0
  - 20000.0
  - reoptjl/models.py&#58;CHPInputs.supplementary&#95;firing&#95;installed&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hour
* - CHP.supplementary&#95;firing&#95;max&#95;ratio
  - FloatField
  - unknown
  - Ratio of max fired steam capacity relative to the steam generated by the CHP system when running at rated capacity. Relevant only for combustion&#95;turbine prime&#95;mover
  - 1.0
  - maximum&#58; 10.0, minimum&#58; 0.0
  - 1.0
  - 1.0
  - reoptjl/models.py&#58;CHPInputs.supplementary&#95;firing&#95;max&#95;ratio
* - CHP.tech&#95;sizes&#95;for&#95;cost&#95;curve
  - ArrayField
  - unknown
  - Capacity intervals correpsonding to cost rates in installed&#95;cost&#95;per&#95;kW, in kW
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.tech&#95;sizes&#95;for&#95;cost&#95;curve
* - CHP.thermal&#95;efficiency&#95;full&#95;load
  - FloatField
  - unknown
  - CHP fraction of fuel energy converted to hot&#45;thermal energy at full electric load
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.thermal&#95;efficiency&#95;full&#95;load
* - CHP.thermal&#95;efficiency&#95;half&#95;load
  - FloatField
  - unknown
  - CHP fraction of fuel energy converted to hot&#45;thermal energy at half electric load
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Calculated by REopt.CHP
  - reoptjl/models.py&#58;CHPInputs.thermal&#95;efficiency&#95;half&#95;load
* - CHP.unavailability&#95;periods
  - ArrayField
  - unknown
  - CHP unavailability periods for scheduled and unscheduled maintenance, list of dictionaries with keys of &#91;'month', 'start&#95;week&#95;of&#95;month', 'start&#95;day&#95;of&#95;week', 'start&#95;hour', 'duration&#95;hours'&#93; all values are one&#45;indexed and start&#95;day&#95;of&#95;week uses 1 for Monday, 7 for Sunday
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; chp&#45;constructor&#45;cooling&#45;sizing&#45;enabled.
  - reoptjl/models.py&#58;CHPInputs.unavailability&#95;periods
* - CHP.utility&#95;ibi&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs offset by utility incentives
  - 0
  - maximum&#58; 1, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;CHPInputs.utility&#95;ibi&#95;fraction
* - CHP.utility&#95;ibi&#95;max
  - FloatField
  - unknown
  - Maximum dollar value of utility percentage&#45;based capital cost incentive
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;CHPInputs.utility&#95;ibi&#95;max
* - CHP.utility&#95;rebate&#95;max
  - FloatField
  - unknown
  - Maximum utility rebate
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;CHPInputs.utility&#95;rebate&#95;max
* - CHP.utility&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - Utility rebate based on installed capacity
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;CHPInputs.utility&#95;rebate&#95;per&#95;kw
```

### Reviewed API and standalone Julia differences

```{list-table}
:header-rows: 1

* - Field
  - Effective API
  - Standalone Julia
  - Context
  - Evidence
* - CHP.production&#95;incentive&#95;max&#95;kw
  - 0.0
  - 1000000000.0
  - Omitted input
  - chp&#45;field&#45;defaults; chp&#45;constructor&#45;electric&#45;load&#45;sizing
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
* - CHP.fuel2&#95;emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;mmbtu
  - Single fuel; no secondary emissions factor
  - In the worker payload for Julia
  - Omitted at this stage
  - chp&#45;remaining&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CHP.fuel2&#95;emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;mmbtu
  - Secondary fuel is propane; factor omitted &#40;lb/MMBtu&#41;
  - In the worker payload for Julia
  - 139.16
  - chp&#45;standard&#45;fuel&#45;propane; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CHP.fuel2&#95;emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;mmbtu
  - Custom secondary fuel; factor supplied &#40;lb/MMBtu&#41;
  - In the worker payload for Julia
  - 60.0
  - chp&#45;custom&#45;fuels&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CHP.fuel2&#95;type
  - No secondary fuel inputs
  - In the worker payload for Julia
  - Omitted at this stage
  - chp&#45;monthly&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CHP.fuel2&#95;type
  - Secondary fuel price and switch year; fuel type omitted
  - In the worker payload for Julia
  - "natural&#95;gas"
  - chp&#45;scalar&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CHP.fuel2&#95;type
  - Secondary fuel type supplied explicitly
  - After v3 validation
  - "propane"
  - chp&#45;explicit&#45;fuel; reoptjl/models.py&#58;CHPInputs.clean
* - CHP.name
  - Single CHP object; name omitted
  - In the worker payload for Julia
  - "CHP"
  - chp&#45;remaining&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CHP.name
  - First CHP array entry; name omitted
  - In the worker payload for Julia
  - "CHP0"
  - chp&#45;unnamed&#45;array&#45;member; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CHP.operating&#95;reserve&#95;required&#95;fraction
  - Grid&#45;connected; 30% supplied but overridden
  - In the worker payload for Julia
  - 0.00%
  - chp&#45;reserve&#45;grid&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CHP.operating&#95;reserve&#95;required&#95;fraction
  - Off&#45;grid; reserve omitted
  - In the worker payload for Julia
  - 0.00%
  - chp&#45;reserve&#45;off&#45;grid&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CHP.operating&#95;reserve&#95;required&#95;fraction
  - Off&#45;grid; 30% supplied and preserved
  - In the worker payload for Julia
  - 30.00%
  - chp&#45;reserve&#45;off&#45;grid&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CHP.prime&#95;mover
  - Prime mover omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - chp&#45;field&#45;defaults; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CHP.prime&#95;mover
  - Reciprocating engine supplied explicitly
  - In the worker payload for Julia
  - "recip&#95;engine"
  - chp&#45;fields&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```

### Fuel-price input shape

The worker serializer sent the primary price as a number (7 USD/MMBtu) for the single-price fixture. It kept the 12 monthly prices as an array in the monthly fixture.

The API rejects a submitted CHP group without a primary price, dual-fuel inputs without a secondary price, and a long-term fuel switch combined with a fuel limit.
