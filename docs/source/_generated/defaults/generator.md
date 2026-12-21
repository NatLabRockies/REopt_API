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
* - Generator.can&#95;curtail
  - BooleanField
  - unitless
  - True/False for if technology has the ability to curtail energy production.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;GeneratorInputs.can&#95;curtail
* - Generator.can&#95;export&#95;beyond&#95;nem&#95;limit
  - BooleanField
  - unitless
  - True/False for if technology can export energy beyond the annual site load &#40;and be compensated for that energy at the export&#95;rate&#95;beyond&#95;net&#95;metering&#95;limit&#41;.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;GeneratorInputs.can&#95;export&#95;beyond&#95;nem&#95;limit
* - Generator.can&#95;net&#95;meter
  - BooleanField
  - unitless
  - True/False for if technology has option to participate in net metering agreement with utility. Note that a technology can only participate in either net metering or wholesale rates &#40;not both&#41;.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;GeneratorInputs.can&#95;net&#95;meter
* - Generator.can&#95;wholesale
  - BooleanField
  - unitless
  - True/False for if technology has option to export energy that is compensated at the wholesale&#95;rate. Note that a technology can only participate in either net metering or wholesale rates &#40;not both&#41;.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;GeneratorInputs.can&#95;wholesale
* - Generator.electric&#95;efficiency&#95;full&#95;load
  - FloatField
  - unknown
  - Electric efficiency of the generator running at full load.
  - 0.322
  - maximum&#58; 1.0, minimum&#58; 0.0
  - 0.322
  - 0.322
  - reoptjl/models.py&#58;GeneratorInputs.electric&#95;efficiency&#95;full&#95;load
* - Generator.electric&#95;efficiency&#95;half&#95;load
  - FloatField
  - unknown
  - Electric efficiency of the generator running at half load. Defaults to electric&#95;efficiency&#95;full&#95;load.
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - Calculated by GeneratorInputs.clean
  - Calculated by REopt.Generator
  - reoptjl/models.py&#58;GeneratorInputs.electric&#95;efficiency&#95;half&#95;load
* - Generator.emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;gal
  - FloatField
  - unknown
  - Pounds of CO2e emitted per gallon of generator fuel burned.
  - 22.58
  - maximum&#58; 10000.0, minimum&#58; 0
  - 22.58
  - 22.58
  - reoptjl/models.py&#58;GeneratorInputs.emissions&#95;factor&#95;lb&#95;CO2&#95;per&#95;gal
* - Generator.emissions&#95;factor&#95;lb&#95;NOx&#95;per&#95;gal
  - FloatField
  - unknown
  - Pounds of NOx emitted per gallon of generator fuel burned.
  - 0.0775544
  - maximum&#58; 10000.0, minimum&#58; 0
  - 0.0775544
  - 0.0775544
  - reoptjl/models.py&#58;GeneratorInputs.emissions&#95;factor&#95;lb&#95;NOx&#95;per&#95;gal
* - Generator.emissions&#95;factor&#95;lb&#95;PM25&#95;per&#95;gal
  - FloatField
  - unknown
  - Pounds of PM2.5 emitted per gallon of generator fuel burned.
  - 0.0
  - maximum&#58; 10000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;GeneratorInputs.emissions&#95;factor&#95;lb&#95;PM25&#95;per&#95;gal
* - Generator.emissions&#95;factor&#95;lb&#95;SO2&#95;per&#95;gal
  - FloatField
  - unknown
  - Pounds of SO2 emitted per gallon of generator fuel burned.
  - 0.040020476
  - maximum&#58; 10000.0, minimum&#58; 0
  - 0.040020476
  - 0.040020476
  - reoptjl/models.py&#58;GeneratorInputs.emissions&#95;factor&#95;lb&#95;SO2&#95;per&#95;gal
* - Generator.existing&#95;kw
  - FloatField
  - unknown
  - Existing diesel generator size
  - 0
  - maximum&#58; 100000.0, minimum&#58; 0
  - 0
  - 0
  - reoptjl/models.py&#58;GeneratorInputs.existing&#95;kw
* - Generator.federal&#95;itc&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs that are credited towards federal taxes
  - 0.0
  - maximum&#58; 1, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;GeneratorInputs.federal&#95;itc&#95;fraction
* - Generator.federal&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - Federal rebates based on installed capacity
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;GeneratorInputs.federal&#95;rebate&#95;per&#95;kw
* - Generator.fuel&#95;avail&#95;gal
  - FloatField
  - unknown
  - On&#45;site generator fuel available in gallons per year.
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0.0
  - 1000000000.0
  - 1000000000.0
  - reoptjl/models.py&#58;GeneratorInputs.fuel&#95;avail&#95;gal
* - Generator.fuel&#95;cost&#95;per&#95;gallon
  - FloatField
  - unknown
  - Diesel cost in &#36;/gallon
  - 3.75
  - maximum&#58; 100.0, minimum&#58; 0.0
  - 3.75
  - 3.75
  - reoptjl/models.py&#58;GeneratorInputs.fuel&#95;cost&#95;per&#95;gallon
* - Generator.fuel&#95;higher&#95;heating&#95;value&#95;kwh&#95;per&#95;gal
  - FloatField
  - unknown
  - Higher heating value of the generator fuel in kWh/gal. Defaults to the HHV of diesel.
  - 40.7
  - maximum&#58; 100000000.0, minimum&#58; 1e&#45;06
  - 40.7
  - 40.7
  - reoptjl/models.py&#58;GeneratorInputs.fuel&#95;higher&#95;heating&#95;value&#95;kwh&#95;per&#95;gal
* - Generator.fuel&#95;renewable&#95;energy&#95;fraction
  - FloatField
  - unknown
  - Fraction of the generator fuel considered renewable.
  - 0.0
  - maximum&#58; 1, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;GeneratorInputs.fuel&#95;renewable&#95;energy&#95;fraction
* - Generator.installed&#95;cost&#95;per&#95;kw
  - FloatField
  - USD/kW
  - Installed diesel generator cost in &#36;/kW
  - Not declared
  - maximum&#58; 100000.0, minimum&#58; 0.0
  - Settings.off&#95;grid&#95;flag = true&#58; 880.0; Generator.only&#95;runs&#95;during&#95;grid&#95;outage = true and Settings.off&#95;grid&#95;flag = false&#58; 650.0; Generator.only&#95;runs&#95;during&#95;grid&#95;outage = false and Settings.off&#95;grid&#95;flag = false&#58; 800.0
  - Generator.off&#95;grid&#95;flag = true&#58; 880; Generator.off&#95;grid&#95;flag = false and Generator.only&#95;runs&#95;during&#95;grid&#95;outage = true&#58; 650.0; Generator.off&#95;grid&#95;flag = false and Generator.only&#95;runs&#95;during&#95;grid&#95;outage = false&#58; 800.0
  - reoptjl/models.py&#58;GeneratorInputs.installed&#95;cost&#95;per&#95;kw
* - Generator.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - 0.0
  - maximum&#58; 1, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;GeneratorInputs.macrs&#95;bonus&#95;fraction
* - Generator.macrs&#95;itc&#95;reduction
  - FloatField
  - unknown
  - Percent of the ITC value by which depreciable basis is reduced
  - 0.0
  - maximum&#58; 1, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;GeneratorInputs.macrs&#95;itc&#95;reduction
* - Generator.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - 0
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - 0
  - 0
  - reoptjl/models.py&#58;GeneratorInputs.macrs&#95;option&#95;years
* - Generator.max&#95;kw
  - FloatField
  - unknown
  - Maximum diesel generator size constraint for optimization. Set to zero to disable PV
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000000.0
  - 1000000.0
  - reoptjl/models.py&#58;GeneratorInputs.max&#95;kw
* - Generator.min&#95;kw
  - FloatField
  - unknown
  - Minimum diesel generator size constraint for optimization
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0
  - reoptjl/models.py&#58;GeneratorInputs.min&#95;kw
* - Generator.min&#95;turn&#95;down&#95;fraction
  - FloatField
  - unknown
  - Minimum generator loading in percent of capacity &#40;size&#95;kw&#41;.
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.0
  - Settings.off&#95;grid&#95;flag = false&#58; 0.0; Settings.off&#95;grid&#95;flag = true&#58; 0.15
  - Generator.off&#95;grid&#95;flag = false&#58; 0.0; Generator.off&#95;grid&#95;flag = true&#58; 0.15
  - reoptjl/models.py&#58;GeneratorInputs.min&#95;turn&#95;down&#95;fraction
* - Generator.om&#95;cost&#95;per&#95;kw
  - FloatField
  - unknown
  - Annual diesel generator fixed operations and maintenance costs in &#36;/kW
  - Not declared
  - maximum&#58; 1000.0, minimum&#58; 0.0
  - Settings.off&#95;grid&#95;flag = false&#58; 20.0; Settings.off&#95;grid&#95;flag = true&#58; 10.0
  - Generator.off&#95;grid&#95;flag = false&#58; 20.0; Generator.off&#95;grid&#95;flag = true&#58; 10.0
  - reoptjl/models.py&#58;GeneratorInputs.om&#95;cost&#95;per&#95;kw
* - Generator.om&#95;cost&#95;per&#95;kwh
  - FloatField
  - unknown
  - Diesel generator per unit production &#40;variable&#41; operations and maintenance costs in &#36;/kWh
  - 0.0
  - maximum&#58; 1000.0, minimum&#58; 0.0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;GeneratorInputs.om&#95;cost&#95;per&#95;kwh
* - Generator.only&#95;runs&#95;during&#95;grid&#95;outage
  - BooleanField
  - unitless
  - Determines if the generator can run only during grid outage or all the time.
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;GeneratorInputs.only&#95;runs&#95;during&#95;grid&#95;outage
* - Generator.production&#95;incentive&#95;max&#95;benefit
  - FloatField
  - unknown
  - Maximum annual value in present terms of production&#45;based incentives
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000000.0
  - 1000000000.0
  - reoptjl/models.py&#58;GeneratorInputs.production&#95;incentive&#95;max&#95;benefit
* - Generator.production&#95;incentive&#95;max&#95;kw
  - FloatField
  - unknown
  - Maximum system size eligible for production&#45;based incentive
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 1000000000.0
  - reoptjl/models.py&#58;GeneratorInputs.production&#95;incentive&#95;max&#95;kw
* - Generator.production&#95;incentive&#95;per&#95;kwh
  - FloatField
  - unknown
  - Production&#45;based incentive value
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;GeneratorInputs.production&#95;incentive&#95;per&#95;kwh
* - Generator.production&#95;incentive&#95;years
  - IntegerField
  - unknown
  - Duration of production&#45;based incentives from installation date
  - 0
  - maximum&#58; 100, minimum&#58; 0
  - 0
  - 0
  - reoptjl/models.py&#58;GeneratorInputs.production&#95;incentive&#95;years
* - Generator.replace&#95;cost&#95;per&#95;kw
  - FloatField
  - USD/kW
  - Per kW replacement cost for generator capacity. Replacement costs are considered tax deductible.
  - Not declared
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - Calculated by InputValidator.cross&#95;clean
  - Calculated by REopt.Generator
  - reoptjl/models.py&#58;GeneratorInputs.replace&#95;cost&#95;per&#95;kw
* - Generator.replacement&#95;year
  - IntegerField
  - unknown
  - Project year in which generator capacity will be replaced at a cost of replace&#95;cost&#95;per&#95;kw.
  - Not declared
  - maximum&#58; 100, minimum&#58; 0
  - Calculated by InputValidator.cross&#95;clean
  - Calculated by REopt.Generator
  - reoptjl/models.py&#58;GeneratorInputs.replacement&#95;year
* - Generator.sells&#95;energy&#95;back&#95;to&#95;grid
  - BooleanField
  - unitless
  - Determines if generator can participate in NEM and wholesale markets. Accepted in the pilot but not advertised by v3 help.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;GeneratorInputs.sells&#95;energy&#95;back&#95;to&#95;grid
* - Generator.state&#95;ibi&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs offset by state incentives
  - 0
  - maximum&#58; 1, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;GeneratorInputs.state&#95;ibi&#95;fraction
* - Generator.state&#95;ibi&#95;max
  - FloatField
  - unknown
  - Maximum dollar value of state percentage&#45;based capital cost incentive
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;GeneratorInputs.state&#95;ibi&#95;max
* - Generator.state&#95;rebate&#95;max
  - FloatField
  - unknown
  - Maximum state rebate
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;GeneratorInputs.state&#95;rebate&#95;max
* - Generator.state&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - State rebate based on installed capacity
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;GeneratorInputs.state&#95;rebate&#95;per&#95;kw
* - Generator.utility&#95;ibi&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs offset by utility incentives
  - 0
  - maximum&#58; 1, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;GeneratorInputs.utility&#95;ibi&#95;fraction
* - Generator.utility&#95;ibi&#95;max
  - FloatField
  - unknown
  - Maximum dollar value of utility percentage&#45;based capital cost incentive
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;GeneratorInputs.utility&#95;ibi&#95;max
* - Generator.utility&#95;rebate&#95;max
  - FloatField
  - unknown
  - Maximum utility rebate
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;GeneratorInputs.utility&#95;rebate&#95;max
* - Generator.utility&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - Utility rebate based on installed capacity
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;GeneratorInputs.utility&#95;rebate&#95;per&#95;kw
```

### Reviewed API and standalone Julia differences

```{list-table}
:header-rows: 1

* - Field
  - Effective API
  - Standalone Julia
  - Context
  - Evidence
* - Generator.max&#95;kw
  - 1000000000.0
  - 1000000.0
  - Omitted input
  - generation&#45;scalar&#45;defaults; generator&#45;omitted
* - Generator.production&#95;incentive&#95;max&#95;kw
  - 0.0
  - 1000000000.0
  - Omitted input
  - generation&#45;scalar&#45;defaults; generator&#45;omitted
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
* - Generator.electric&#95;efficiency&#95;half&#95;load
  - Half&#45;load efficiency omitted; full&#45;load efficiency uses its API default
  - In the worker payload for Julia
  - 32.20%
  - generation&#45;scalar&#45;defaults; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Generator.electric&#95;efficiency&#95;half&#95;load
  - Nonzero half&#45;load efficiency supplied explicitly
  - In the worker payload for Julia
  - 30.00%
  - generation&#45;scalar&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Generator.electric&#95;efficiency&#95;half&#95;load
  - Explicit zero at half load; full&#45;load efficiency supplied as 38%
  - In the worker payload for Julia
  - 38.00%
  - generator&#45;half&#45;load&#45;explicit&#45;zero; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Generator.installed&#95;cost&#95;per&#95;kw
  - Grid&#45;connected, outage only; cost omitted
  - After v3 validation
  - 650 USD/kW
  - generator&#45;grid&#45;outage; reoptjl/validators.py&#58;InputValidator.cross&#95;clean
* - Generator.installed&#95;cost&#95;per&#95;kw
  - Grid&#45;connected, operation not limited to outages; cost omitted
  - After v3 validation
  - 800 USD/kW
  - generator&#45;grid&#45;continuous; reoptjl/validators.py&#58;InputValidator.cross&#95;clean
* - Generator.installed&#95;cost&#95;per&#95;kw
  - Off&#45;grid; cost omitted
  - After v3 validation
  - 880 USD/kW
  - generator&#45;off&#45;grid; reoptjl/validators.py&#58;InputValidator.cross&#95;clean
* - Generator.installed&#95;cost&#95;per&#95;kw
  - Explicit zero submitted
  - In the worker payload for Julia
  - 0 USD/kW
  - generator&#45;explicit&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Generator.replacement&#95;year
  - Grid&#45;connected, 30&#45;year analysis; replacement year omitted
  - In the worker payload for Julia
  - 30
  - generator&#45;grid&#45;defaults&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Generator.replacement&#95;year
  - Off&#45;grid; replacement year omitted
  - In the worker payload for Julia
  - 10
  - generator&#45;off&#45;grid&#45;defaults&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Generator.replacement&#95;year
  - Off&#45;grid; replacement year supplied explicitly
  - In the worker payload for Julia
  - 7
  - generator&#45;explicit&#45;operating&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```
