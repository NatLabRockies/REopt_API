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
* - Financial.CO2&#95;cost&#95;escalation&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Annual nominal Social Cost of CO2 escalation rate &#40;as a decimal&#41;.
  - 0.042173
  - maximum&#58; 1, minimum&#58; &#45;1
  - 0.042173
  - 0.042173
  - reoptjl/models.py&#58;FinancialInputs.CO2&#95;cost&#95;escalation&#95;rate&#95;fraction
* - Financial.CO2&#95;cost&#95;per&#95;tonne
  - FloatField
  - unknown
  - Social Cost of CO2 in the first year of the analysis. Units are US dollars per metric ton of CO2. The default of &#36;51/t is the 2020 value &#40;using a 3 pct discount rate&#41; estimated by the U.S. Interagency Working Group on Social Cost of Greenhouse Gases.
  - 51.0
  - maximum&#58; 1000000.0, minimum&#58; 0
  - 51.0
  - 51.0
  - reoptjl/models.py&#58;FinancialInputs.CO2&#95;cost&#95;per&#95;tonne
* - Financial.NOx&#95;cost&#95;escalation&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Annual nominal escalation rate of the public health cost of 1 tonne of NOx emissions &#40;as a decimal&#41;. The default value is calculated from the EASIUR model for a height of 150m.
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.NOx&#95;cost&#95;escalation&#95;rate&#95;fraction
* - Financial.NOx&#95;grid&#95;cost&#95;per&#95;tonne
  - FloatField
  - unknown
  - Public health cost of NOx emissions from grid electricity in the first year of the analysis. Units are US dollars per metric ton. Default values for the U.S. obtained from the EASIUR model.
  - Not declared
  - maximum&#58; 1000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.NOx&#95;grid&#95;cost&#95;per&#95;tonne
* - Financial.NOx&#95;onsite&#95;fuelburn&#95;cost&#95;per&#95;tonne
  - FloatField
  - unknown
  - Public health cost of NOx from onsite fuelburn in the first year of the analysis. Units are US dollars per metric ton. Default values for the U.S. obtained from the EASIUR model.
  - Not declared
  - maximum&#58; 1000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.NOx&#95;onsite&#95;fuelburn&#95;cost&#95;per&#95;tonne
* - Financial.PM25&#95;cost&#95;escalation&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Annual nominal escalation rate of the public health cost of 1 tonne of PM2.5 emissions &#40;as a decimal&#41;. The default value is calculated from the EASIUR model for a height of 150m.
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.PM25&#95;cost&#95;escalation&#95;rate&#95;fraction
* - Financial.PM25&#95;grid&#95;cost&#95;per&#95;tonne
  - FloatField
  - unknown
  - Public health cost of PM2.5 emissions from grid electricity in the first year of the analysis. Units are US dollars per metric ton. Default values for the U.S. obtained from the EASIUR model.
  - Not declared
  - maximum&#58; 1000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.PM25&#95;grid&#95;cost&#95;per&#95;tonne
* - Financial.PM25&#95;onsite&#95;fuelburn&#95;cost&#95;per&#95;tonne
  - FloatField
  - unknown
  - Public health cost of PM2.5 from onsite fuelburn in the first year of the analysis. Units are US dollars per metric ton. Default values for the U.S. obtained from the EASIUR model.
  - Not declared
  - maximum&#58; 1000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.PM25&#95;onsite&#95;fuelburn&#95;cost&#95;per&#95;tonne
* - Financial.SO2&#95;cost&#95;escalation&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Annual nominal escalation rate of the public health cost of 1 tonne of SO2 emissions &#40;as a decimal&#41;. The default value is calculated from the EASIUR model for a height of 150m.
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.SO2&#95;cost&#95;escalation&#95;rate&#95;fraction
* - Financial.SO2&#95;grid&#95;cost&#95;per&#95;tonne
  - FloatField
  - unknown
  - Public health cost of SO2 emissions from grid electricity in the first year of the analysis. Units are US dollars per metric ton. Default values for the U.S. obtained from the EASIUR model.
  - Not declared
  - maximum&#58; 1000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.SO2&#95;grid&#95;cost&#95;per&#95;tonne
* - Financial.SO2&#95;onsite&#95;fuelburn&#95;cost&#95;per&#95;tonne
  - FloatField
  - unknown
  - Public health cost of SO2 from onsite fuelburn in the first year of the analysis. Units are US dollars per metric ton. Default values for the U.S. obtained from the EASIUR model.
  - Not declared
  - maximum&#58; 1000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.SO2&#95;onsite&#95;fuelburn&#95;cost&#95;per&#95;tonne
* - Financial.analysis&#95;years
  - IntegerField
  - unknown
  - Analysis period in years. Must be integer.
  - 25
  - maximum&#58; 75, minimum&#58; 1
  - 25
  - 25
  - reoptjl/models.py&#58;FinancialInputs.analysis&#95;years
* - Financial.boiler&#95;fuel&#95;cost&#95;escalation&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Annual nominal boiler fuel cost escalation rate
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.boiler&#95;fuel&#95;cost&#95;escalation&#95;rate&#95;fraction
* - Financial.chp&#95;fuel&#95;cost&#95;escalation&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Annual nominal chp fuel cost escalation rate
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.chp&#95;fuel&#95;cost&#95;escalation&#95;rate&#95;fraction
* - Financial.elec&#95;cost&#95;escalation&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Annual nominal utility electricity cost escalation rate.
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.elec&#95;cost&#95;escalation&#95;rate&#95;fraction
* - Financial.existing&#95;boiler&#95;fuel&#95;cost&#95;escalation&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Annual nominal existing boiler fuel cost escalation rate
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.existing&#95;boiler&#95;fuel&#95;cost&#95;escalation&#95;rate&#95;fraction
* - Financial.generator&#95;fuel&#95;cost&#95;escalation&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Annual nominal boiler fuel cost escalation rate
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.generator&#95;fuel&#95;cost&#95;escalation&#95;rate&#95;fraction
* - Financial.max&#95;initial&#95;capital&#95;costs&#95;before&#95;incentives
  - FloatField
  - unknown
  - Maximum up&#45;front capital cost for all technologies, excluding replacement costs and incentives &#91;&#36;&#93;.
  - Not declared
  - maximum&#58; 1000000000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;FinancialInputs.max&#95;initial&#95;capital&#95;costs&#95;before&#95;incentives
* - Financial.microgrid&#95;upgrade&#95;cost&#95;fraction
  - FloatField
  - unknown
  - Additional cost, in percent of non&#45;islandable capital costs, to make a distributed energy system islandable from the grid and able to serve critical loads. Includes all upgrade costs such as additional labor and critical load panels. Costs apply only when modeling outages using the outage&#95;start&#95;time&#95;steps, outage&#95;durations, and outage&#95;probabilities inputs, and do not apply when modeling a single outage using outage&#95;start&#95;time&#95;step and outage&#95;end&#95;time&#95;step.
  - 0
  - maximum&#58; 1, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;FinancialInputs.microgrid&#95;upgrade&#95;cost&#95;fraction
* - Financial.min&#95;initial&#95;capital&#95;costs&#95;before&#95;incentives
  - FloatField
  - unknown
  - Minimum up&#45;front capital cost for all technologies, excluding replacement costs and incentives &#91;&#36;&#93;.
  - Not declared
  - maximum&#58; 1000000000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;FinancialInputs.min&#95;initial&#95;capital&#95;costs&#95;before&#95;incentives
* - Financial.offgrid&#95;other&#95;annual&#95;costs
  - FloatField
  - unknown
  - Only applicable when off&#95;grid&#95;flag is true. These per year costs are considered tax deductible for owner.
  - 0.0
  - maximum&#58; 1000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;FinancialInputs.offgrid&#95;other&#95;annual&#95;costs
* - Financial.offgrid&#95;other&#95;capital&#95;costs
  - FloatField
  - unknown
  - Only applicable when off&#95;grid&#95;flag is true, applies a straight&#45;line depreciation to this capex cost, reducing taxable income.
  - 0.0
  - maximum&#58; 1000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;FinancialInputs.offgrid&#95;other&#95;capital&#95;costs
* - Financial.offtaker&#95;discount&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Nominal energy offtaker discount rate. In single ownership model the offtaker is also the generation owner.
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.offtaker&#95;discount&#95;rate&#95;fraction
* - Financial.offtaker&#95;tax&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Host tax rate
  - Not declared
  - maximum&#58; 0.999, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.offtaker&#95;tax&#95;rate&#95;fraction
* - Financial.om&#95;cost&#95;escalation&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Annual nominal O&#38;M cost escalation rate
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.om&#95;cost&#95;escalation&#95;rate&#95;fraction
* - Financial.owner&#95;discount&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Nominal generation owner discount rate. Used for two party financing model. In two party ownership model the offtaker does not own the generator&#40;s&#41;.
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - Calculated by FinancialInputs.clean
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.owner&#95;discount&#95;rate&#95;fraction
* - Financial.owner&#95;tax&#95;rate&#95;fraction
  - FloatField
  - unknown
  - Generation owner tax rate. Used for two party financing model. In two party ownership model the offtaker does not own the generator&#40;s&#41;.
  - Not declared
  - maximum&#58; 0.999, minimum&#58; 0
  - Calculated by FinancialInputs.clean
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.owner&#95;tax&#95;rate&#95;fraction
* - Financial.third&#95;party&#95;ownership
  - BooleanField
  - unitless
  - Specify if ownership model is direct ownership or two party. In two party model the offtaker does not purcharse the generation technologies, but pays the generation owner for energy from the generator&#40;s&#41;.
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Calculated by REopt.Financial
  - reoptjl/models.py&#58;FinancialInputs.third&#95;party&#95;ownership
* - Financial.value&#95;of&#95;lost&#95;load&#95;per&#95;kwh
  - FloatField
  - unknown
  - Value placed on unmet site load during grid outages. Units are US dollars per unmet kilowatt&#45;hour. The value of lost load &#40;VoLL&#41; is used to determine outage costs by multiplying VoLL by unserved load for each outage start time and duration. Only applies when modeling outages using the outage&#95;start&#95;time&#95;steps, outage&#95;durations, and outage&#95;probabilities inputs, and do not apply when modeling a single outage using outage&#95;start&#95;time&#95;step and outage&#95;end&#95;time&#95;step.
  - 0
  - maximum&#58; 1000000.0, minimum&#58; 0
  - 0
  - 1.0
  - reoptjl/models.py&#58;FinancialInputs.value&#95;of&#95;lost&#95;load&#95;per&#95;kwh
```

### Reviewed API and standalone Julia differences

```{list-table}
:header-rows: 1

* - Field
  - Effective API
  - Standalone Julia
  - Context
  - Evidence
* - Financial.value&#95;of&#95;lost&#95;load&#95;per&#95;kwh
  - 0
  - 1.0
  - Omitted input
  - site&#45;financial&#45;omitted; financial&#45;commercial&#45;outside&#45;camx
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
* - Financial.microgrid&#95;upgrade&#95;cost&#95;fraction
  - Grid&#45;connected; field omitted
  - In the worker payload for Julia
  - 0.00%
  - site&#45;financial&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Financial.microgrid&#95;upgrade&#95;cost&#95;fraction
  - Grid&#45;connected; explicit null
  - In the worker payload for Julia
  - 30.00%
  - financial&#45;microgrid&#45;null&#45;grid; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Financial.microgrid&#95;upgrade&#95;cost&#95;fraction
  - Off&#45;grid; explicit null
  - In the worker payload for Julia
  - 0.00%
  - financial&#45;off&#45;grid&#45;costs; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Financial.offtaker&#95;discount&#95;rate&#95;fraction
  - Rate omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - financial&#45;omitted&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Financial.offtaker&#95;discount&#95;rate&#95;fraction
  - Rate supplied explicitly
  - In the worker payload for Julia
  - 7.00%
  - financial&#45;explicit&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Financial.offtaker&#95;discount&#95;rate&#95;fraction
  - Commercial/industrial sector helper
  - Standalone Julia
  - 5.86%
  - financial&#45;julia&#45;commercial; src/core/utils.jl&#58;REopt.get&#95;sector&#95;defaults
* - Financial.offtaker&#95;discount&#95;rate&#95;fraction
  - Federal direct&#45;purchase sector helper, Colorado
  - Standalone Julia
  - 4.50%
  - financial&#45;julia&#45;federal; src/core/utils.jl&#58;REopt.get&#95;sector&#95;defaults
* - Financial.offtaker&#95;tax&#95;rate&#95;fraction
  - Tax rate omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - storage&#45;financial&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Financial.offtaker&#95;tax&#95;rate&#95;fraction
  - Tax rate supplied explicitly
  - In the worker payload for Julia
  - 23.00%
  - storage&#45;financial&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Financial.owner&#95;discount&#95;rate&#95;fraction
  - Single ownership; supplied owner rate is replaced by the offtaker rate
  - In the worker payload for Julia
  - 7.00%
  - financial&#45;single&#45;owner&#45;rates; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Financial.owner&#95;discount&#95;rate&#95;fraction
  - Third&#45;party ownership; explicit owner rate supplied
  - In the worker payload for Julia
  - 5.00%
  - site&#45;financial&#45;federal&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Financial.owner&#95;discount&#95;rate&#95;fraction
  - Third&#45;party ownership; owner rate omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - financial&#45;third&#45;party&#45;owner&#45;rates&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```

The Julia sector helper examples are not universal defaults for all sectors or procurement types.
