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
* - Wind.acres&#95;per&#95;kw
  - FloatField
  - unknown
  - Land area required per kW of wind capacity in acres/kW; only constrained by this for systems greater than 1500 kW
  - 0.03
  - maximum&#58; 100.0, minimum&#58; 0
  - 0.03
  - 0.03
  - reoptjl/models.py&#58;WindInputs.acres&#95;per&#95;kw
* - Wind.can&#95;curtail
  - BooleanField
  - unitless
  - True/False for if technology has the ability to curtail energy production.
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;WindInputs.can&#95;curtail
* - Wind.can&#95;export&#95;beyond&#95;nem&#95;limit
  - BooleanField
  - unitless
  - True/False for if technology can export energy beyond the annual site load &#40;and be compensated for that energy at the export&#95;rate&#95;beyond&#95;net&#95;metering&#95;limit&#41;.Note that if off&#45;grid is true, can&#95;export&#95;beyond&#95;nem&#95;limit is always set to False.
  - true
  - Not declared
  - Settings.off&#95;grid&#95;flag = false&#58; true; Settings.off&#95;grid&#95;flag = true&#58; false
  - Wind.off&#95;grid&#95;flag = false&#58; true; Wind.off&#95;grid&#95;flag = true&#58; false
  - reoptjl/models.py&#58;WindInputs.can&#95;export&#95;beyond&#95;nem&#95;limit
* - Wind.can&#95;net&#95;meter
  - BooleanField
  - unitless
  - True/False for if technology has option to participate in net metering agreement with utility. Note that a technology can only participate in either net metering or wholesale rates &#40;not both&#41;.Note that if off&#45;grid is true, net metering is always set to False.
  - true
  - Not declared
  - Settings.off&#95;grid&#95;flag = false&#58; true; Settings.off&#95;grid&#95;flag = true&#58; false
  - Wind.off&#95;grid&#95;flag = false&#58; true; Wind.off&#95;grid&#95;flag = true&#58; false
  - reoptjl/models.py&#58;WindInputs.can&#95;net&#95;meter
* - Wind.can&#95;wholesale
  - BooleanField
  - unitless
  - True/False for if technology has option to export energy that is compensated at the wholesale&#95;rate. Note that a technology can only participate in either net metering or wholesale rates &#40;not both&#41;.Note that if off&#45;grid is true, can&#95;wholesale is always set to False.
  - true
  - Not declared
  - Settings.off&#95;grid&#95;flag = false&#58; true; Settings.off&#95;grid&#95;flag = true&#58; false
  - Wind.off&#95;grid&#95;flag = false&#58; true; Wind.off&#95;grid&#95;flag = true&#58; false
  - reoptjl/models.py&#58;WindInputs.can&#95;wholesale
* - Wind.federal&#95;itc&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs that are credited towards federal taxes
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.Wind
  - reoptjl/models.py&#58;WindInputs.federal&#95;itc&#95;fraction
* - Wind.federal&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - Federal rebates based on installed capacity
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;WindInputs.federal&#95;rebate&#95;per&#95;kw
* - Wind.installed&#95;cost&#95;per&#95;kw
  - FloatField
  - unknown
  - Installed cost in &#36;/kW. Default cost is determined based on size&#95;class.
  - Not declared
  - maximum&#58; 100000.0, minimum&#58; 0
  - Lookup&#58; WIND&#95;COST&#95;DEFAULTS &#40;Wind.size&#95;class&#41;
  - Calculated by REopt.Wind
  - reoptjl/models.py&#58;WindInputs.installed&#95;cost&#95;per&#95;kw
* - Wind.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.Wind
  - reoptjl/models.py&#58;WindInputs.macrs&#95;bonus&#95;fraction
* - Wind.macrs&#95;itc&#95;reduction
  - FloatField
  - unknown
  - Percent of the ITC value by which depreciable basis is reduced
  - 0.5
  - maximum&#58; 1, minimum&#58; 0
  - 0.5
  - 0.5
  - reoptjl/models.py&#58;WindInputs.macrs&#95;itc&#95;reduction
* - Wind.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - No value assigned at this stage.
  - Calculated by REopt.Wind
  - reoptjl/models.py&#58;WindInputs.macrs&#95;option&#95;years
* - Wind.max&#95;kw
  - FloatField
  - unknown
  - Maximum size constraint for optimization.
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000000.0
  - 1000000000.0
  - reoptjl/models.py&#58;WindInputs.max&#95;kw
* - Wind.min&#95;kw
  - FloatField
  - unknown
  - Minimum PV size constraint for optimization
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;WindInputs.min&#95;kw
* - Wind.om&#95;cost&#95;per&#95;kw
  - FloatField
  - unknown
  - Annual operations and maintenance costs in &#36;/kW
  - 43
  - maximum&#58; 1000.0, minimum&#58; 0
  - 43
  - 43.0
  - reoptjl/models.py&#58;WindInputs.om&#95;cost&#95;per&#95;kw
* - Wind.operating&#95;reserve&#95;required&#95;fraction
  - FloatField
  - unknown
  - Only applicable when off&#95;grid&#95;flag=True; defaults to 0.5 &#40;50 pct&#41; for off&#45;grid scenarios and fixed at 0 otherwise.Required operating reserves applied to each timestep as a fraction of wind generation serving load in that timestep.
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - Settings.off&#95;grid&#95;flag = false&#58; 0.0; Settings.off&#95;grid&#95;flag = true&#58; 0.5
  - Wind.off&#95;grid&#95;flag = false&#58; 0.0; Wind.off&#95;grid&#95;flag = true&#58; 0.5
  - reoptjl/models.py&#58;WindInputs.operating&#95;reserve&#95;required&#95;fraction
* - Wind.outage&#95;production&#95;fraction
  - FloatField
  - unknown
  - Fraction of production available during outages. Only applies with multiple outage modeling using inputs outage&#95;start&#95;time&#95;steps and outage&#95;durations.
  - 1.0
  - maximum&#58; 1.0, minimum&#58; 0
  - 1.0
  - 1.0
  - reoptjl/models.py&#58;WindInputs.outage&#95;production&#95;fraction
* - Wind.pressure&#95;atmospheres
  - ArrayField
  - unknown
  - Data downloaded from Wind ToolKit for modeling wind turbine.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - &#91;&#93;
  - reoptjl/models.py&#58;WindInputs.pressure&#95;atmospheres
* - Wind.production&#95;factor&#95;series
  - ArrayField
  - unknown
  - Optional user&#45;defined production factors. Must be normalized to units of kW&#45;AC/kW&#45;DC nameplate, representing the AC power &#40;kW&#41; output per 1 kW&#45;DC of system capacity in each time step. The series must be one year &#40;January through December&#41; of hourly, 30&#45;minute, or 15&#45;minute generation data.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;WindInputs.production&#95;factor&#95;series
* - Wind.production&#95;incentive&#95;max&#95;benefit
  - FloatField
  - unknown
  - Maximum annual value in present terms of production&#45;based incentives
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000000.0
  - 1000000000.0
  - reoptjl/models.py&#58;WindInputs.production&#95;incentive&#95;max&#95;benefit
* - Wind.production&#95;incentive&#95;max&#95;kw
  - FloatField
  - unknown
  - Maximum system size eligible for production&#45;based incentive
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000000.0
  - 1000000000.0
  - reoptjl/models.py&#58;WindInputs.production&#95;incentive&#95;max&#95;kw
* - Wind.production&#95;incentive&#95;per&#95;kwh
  - FloatField
  - unknown
  - Production&#45;based incentive value
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;WindInputs.production&#95;incentive&#95;per&#95;kwh
* - Wind.production&#95;incentive&#95;years
  - IntegerField
  - unknown
  - Duration of production&#45;based incentives from installation date
  - 1
  - maximum&#58; 100, minimum&#58; 0
  - 1
  - 1
  - reoptjl/models.py&#58;WindInputs.production&#95;incentive&#95;years
* - Wind.size&#95;class
  - TextField
  - unknown
  - Turbine size&#45;class. One of &#91;"residential", "commercial", "medium", "large"&#93;. If not provided then the size&#95;class is determined based on the average electric load.
  - ""
  - Not declared
  - No value assigned at this stage.
  - Calculated by REopt.Wind
  - reoptjl/models.py&#58;WindInputs.size&#95;class
* - Wind.state&#95;ibi&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs offset by state incentives
  - 0
  - maximum&#58; 1, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;WindInputs.state&#95;ibi&#95;fraction
* - Wind.state&#95;ibi&#95;max
  - FloatField
  - unknown
  - Maximum dollar value of state percentage&#45;based capital cost incentive
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;WindInputs.state&#95;ibi&#95;max
* - Wind.state&#95;rebate&#95;max
  - FloatField
  - unknown
  - Maximum state rebate
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;WindInputs.state&#95;rebate&#95;max
* - Wind.state&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - State rebate based on installed capacity
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;WindInputs.state&#95;rebate&#95;per&#95;kw
* - Wind.temperature&#95;celsius
  - ArrayField
  - unknown
  - Data downloaded from Wind ToolKit for modeling wind turbine.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - &#91;&#93;
  - reoptjl/models.py&#58;WindInputs.temperature&#95;celsius
* - Wind.utility&#95;ibi&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs offset by utility incentives
  - 0
  - maximum&#58; 1, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;WindInputs.utility&#95;ibi&#95;fraction
* - Wind.utility&#95;ibi&#95;max
  - FloatField
  - unknown
  - Maximum dollar value of utility percentage&#45;based capital cost incentive
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;WindInputs.utility&#95;ibi&#95;max
* - Wind.utility&#95;rebate&#95;max
  - FloatField
  - unknown
  - Maximum utility rebate
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;WindInputs.utility&#95;rebate&#95;max
* - Wind.utility&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - Utility rebate based on installed capacity
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;WindInputs.utility&#95;rebate&#95;per&#95;kw
* - Wind.wind&#95;direction&#95;degrees
  - ArrayField
  - unknown
  - Data downloaded from Wind ToolKit for modeling wind turbine.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - &#91;&#93;
  - reoptjl/models.py&#58;WindInputs.wind&#95;direction&#95;degrees
* - Wind.wind&#95;meters&#95;per&#95;sec
  - ArrayField
  - unknown
  - Data downloaded from Wind ToolKit for modeling wind turbine.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - &#91;&#93;
  - reoptjl/models.py&#58;WindInputs.wind&#95;meters&#95;per&#95;sec
```

### Reviewed API and standalone Julia differences

```{list-table}
:header-rows: 1

* - Field
  - Effective API
  - Standalone Julia
  - Context
  - Evidence
* - Wind.installed&#95;cost&#95;per&#95;kw
  - 6782.0
  - 6728.0
  - commercial
  - wind&#45;class&#45;lookup; wind&#45;julia&#45;commercial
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
* - Wind.installed&#95;cost&#95;per&#95;kw
  - Commercial class; cost omitted
  - After v3 validation
  - 6,782 USD/kW
  - wind&#45;class&#45;lookup; reoptjl/models.py&#58;WindInputs.clean
* - Wind.installed&#95;cost&#95;per&#95;kw
  - Commercial class; cost omitted
  - In the worker payload for Julia
  - 6,782 USD/kW
  - wind&#45;commercial&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Wind.installed&#95;cost&#95;per&#95;kw
  - Commercial class; cost omitted
  - Standalone Julia
  - 6,728 USD/kW
  - wind&#45;julia&#45;commercial; src/core/wind.jl&#58;REopt.Wind
* - Wind.installed&#95;cost&#95;per&#95;kw
  - Commercial class; API cost supplied explicitly
  - Standalone Julia
  - 6,782 USD/kW
  - wind&#45;julia&#45;api&#45;cost; src/core/wind.jl&#58;REopt.Wind
* - Wind.installed&#95;cost&#95;per&#95;kw
  - Class and cost both omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - wind&#45;omitted&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Wind.installed&#95;cost&#95;per&#95;kw
  - Class and cost omitted; average electric load 75 kW
  - Standalone Julia
  - 6,728 USD/kW
  - wind&#45;julia&#45;inferred&#45;class; src/core/wind.jl&#58;REopt.Wind
* - Wind.operating&#95;reserve&#95;required&#95;fraction
  - Grid&#45;connected; 40% supplied but overridden
  - In the worker payload for Julia
  - 0.00%
  - renewables&#45;grid&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Wind.operating&#95;reserve&#95;required&#95;fraction
  - Off&#45;grid; reserve fraction omitted
  - In the worker payload for Julia
  - 50.00%
  - renewables&#45;off&#45;grid&#45;defaults; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Wind.operating&#95;reserve&#95;required&#95;fraction
  - Off&#45;grid; 40% supplied and preserved
  - In the worker payload for Julia
  - 40.00%
  - renewables&#45;off&#45;grid&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```

The commercial cost differs between the v3 worker payload and the standalone Julia constructor. The API supplies its own value before Julia runs; standalone Julia uses its lookup when no cost is passed. These are separate probes, not a full optimization run.
