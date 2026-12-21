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
* - ElectricStorage.battery&#95;replacement&#95;year
  - IntegerField
  - unknown
  - Number of years from start of analysis period to replace battery
  - 10
  - maximum&#58; 75, minimum&#58; 0
  - 10
  - 10
  - reoptjl/models.py&#58;ElectricStorageInputs.battery&#95;replacement&#95;year
* - ElectricStorage.can&#95;export&#95;beyond&#95;nem&#95;limit
  - BooleanField
  - unitless
  - True/False for if technology can export energy beyond the annual site load &#40;and be compensated for that energy at the export&#95;rate&#95;beyond&#95;net&#95;metering&#95;limit&#41;.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;ElectricStorageInputs.can&#95;export&#95;beyond&#95;nem&#95;limit
* - ElectricStorage.can&#95;grid&#95;charge
  - BooleanField
  - unitless
  - Flag to set whether the battery can be charged from the grid, or just onsite generation.
  - Not declared
  - Not declared
  - Settings.off&#95;grid&#95;flag = false&#58; true; Settings.off&#95;grid&#95;flag = true&#58; false
  - Calculated by REopt.ElectricStorage
  - reoptjl/models.py&#58;ElectricStorageInputs.can&#95;grid&#95;charge
* - ElectricStorage.can&#95;net&#95;meter
  - BooleanField
  - unitless
  - True/False for if technology has option to participate in net metering agreement with utility. Note that a technology can only participate in either net metering or wholesale rates &#40;not both&#41;.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;ElectricStorageInputs.can&#95;net&#95;meter
* - ElectricStorage.can&#95;wholesale
  - BooleanField
  - unitless
  - True/False for if technology has option to export energy that is compensated at the wholesale&#95;rate. Note that a technology can only participate in either net metering or wholesale rates &#40;not both&#41;.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;ElectricStorageInputs.can&#95;wholesale
* - ElectricStorage.cost&#95;constant&#95;replacement&#95;year
  - IntegerField
  - unknown
  - Number of years from start of analysis period to apply replace&#95;cost&#95;constant.
  - 10
  - maximum&#58; 75, minimum&#58; 0
  - 10
  - 10
  - reoptjl/models.py&#58;ElectricStorageInputs.cost&#95;constant&#95;replacement&#95;year
* - ElectricStorage.dispatch&#95;strategy
  - TextField
  - unknown
  - Electric storage dispatch strategy can be one of&#58; optimized, peak&#95;shaving&#95;look&#95;ahead, peak&#95;shaving&#95;look&#95;behind, self&#95;consumption, backup, custom&#95;soc, daily&#95;foresight&#95;optimized
  - "optimized"
  - Not declared
  - "optimized"
  - Calculated by REopt.ElectricStorage
  - reoptjl/models.py&#58;ElectricStorageInputs.dispatch&#95;strategy
* - ElectricStorage.fixed&#95;soc&#95;series&#95;fraction
  - ArrayField
  - unknown
  - If provided, SOC &#40;as fraction of total energy capacity&#41; will not be optimized and will instead be fixed to the values providedhere &#43;&#45; the absolute fixed&#95;soc&#95;series&#95;fraction&#95;tolerance. Must be an array of values 0&#45;1 with length equal to 8760&#42;time&#95;steps&#95;per&#95;hour.
  - &#91;&#93;
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; battery&#45;context&#45;fixed&#45;soc.
  - reoptjl/models.py&#58;ElectricStorageInputs.fixed&#95;soc&#95;series&#95;fraction
* - ElectricStorage.fixed&#95;soc&#95;series&#95;fraction&#95;tolerance
  - FloatField
  - unknown
  - Absolute tolerance on fixed&#95;soc&#95;series&#95;fraction to avoid infeasible solutions when fixed&#95;soc&#95;series&#95;fraction is provided.
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ElectricStorage
  - reoptjl/models.py&#58;ElectricStorageInputs.fixed&#95;soc&#95;series&#95;fraction&#95;tolerance
* - ElectricStorage.installed&#95;cost&#95;constant
  - FloatField
  - unknown
  - Fixed upfront cost for battery installation, independent of size.
  - Not declared
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ElectricStorage
  - reoptjl/models.py&#58;ElectricStorageInputs.installed&#95;cost&#95;constant
* - ElectricStorage.installed&#95;cost&#95;per&#95;kw
  - FloatField
  - USD/kW
  - Total upfront battery power capacity costs &#40;e.g. inverter and balance of power systems&#41;
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ElectricStorage
  - reoptjl/models.py&#58;ElectricStorageInputs.installed&#95;cost&#95;per&#95;kw
* - ElectricStorage.installed&#95;cost&#95;per&#95;kwh
  - FloatField
  - USD/kWh
  - Total upfront battery costs
  - Not declared
  - maximum&#58; 10000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ElectricStorage
  - reoptjl/models.py&#58;ElectricStorageInputs.installed&#95;cost&#95;per&#95;kwh
* - ElectricStorage.internal&#95;efficiency&#95;fraction
  - FloatField
  - unknown
  - Battery inherent efficiency independent of inverter and rectifier
  - 0.975
  - maximum&#58; 1.0, minimum&#58; 0
  - 0.975
  - 0.975
  - reoptjl/models.py&#58;ElectricStorageInputs.internal&#95;efficiency&#95;fraction
* - ElectricStorage.inverter&#95;efficiency&#95;fraction
  - FloatField
  - unknown
  - Battery inverter efficiency
  - 0.96
  - maximum&#58; 1.0, minimum&#58; 0
  - 0.96
  - 0.96
  - reoptjl/models.py&#58;ElectricStorageInputs.inverter&#95;efficiency&#95;fraction
* - ElectricStorage.inverter&#95;replacement&#95;year
  - IntegerField
  - unknown
  - Number of years from start of analysis period to replace inverter
  - 10
  - maximum&#58; 75, minimum&#58; 0
  - 10
  - 10
  - reoptjl/models.py&#58;ElectricStorageInputs.inverter&#95;replacement&#95;year
* - ElectricStorage.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ElectricStorage
  - reoptjl/models.py&#58;ElectricStorageInputs.macrs&#95;bonus&#95;fraction
* - ElectricStorage.macrs&#95;itc&#95;reduction
  - FloatField
  - unknown
  - Percent of the ITC value by which depreciable basis is reduced
  - 0.5
  - maximum&#58; 1, minimum&#58; 0
  - 0.5
  - 0.5
  - reoptjl/models.py&#58;ElectricStorageInputs.macrs&#95;itc&#95;reduction
* - ElectricStorage.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - No value assigned at this stage.
  - Calculated by REopt.ElectricStorage
  - reoptjl/models.py&#58;ElectricStorageInputs.macrs&#95;option&#95;years
* - ElectricStorage.max&#95;duration&#95;hours
  - FloatField
  - unknown
  - Maximum amount of time storage can discharge at its rated power capacity
  - 100000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 100000.0
  - 100000.0
  - reoptjl/models.py&#58;ElectricStorageInputs.max&#95;duration&#95;hours
* - ElectricStorage.max&#95;kw
  - FloatField
  - unknown
  - Maximum storage inverter capacity constraint for optimization.
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000000.0
  - 100000.0
  - reoptjl/models.py&#58;ElectricStorageInputs.max&#95;kw
* - ElectricStorage.max&#95;kwh
  - FloatField
  - unknown
  - Maximum energy storage capacity constraint for optimization.
  - 1000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000.0
  - 1000000.0
  - reoptjl/models.py&#58;ElectricStorageInputs.max&#95;kwh
* - ElectricStorage.min&#95;duration&#95;hours
  - FloatField
  - unknown
  - Minimum amount of time storage can discharge at its rated power capacity
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ElectricStorageInputs.min&#95;duration&#95;hours
* - ElectricStorage.min&#95;kw
  - FloatField
  - unknown
  - Minimum storage inverter capacity constraint for optimization.
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;ElectricStorageInputs.min&#95;kw
* - ElectricStorage.min&#95;kwh
  - FloatField
  - unknown
  - Minimum energy storage capacity constraint for optimization.
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;ElectricStorageInputs.min&#95;kwh
* - ElectricStorage.om&#95;cost&#95;fraction&#95;of&#95;installed&#95;cost
  - FloatField
  - unknown
  - Annual O&#38;M cost as a fraction of installed cost.
  - 0.04
  - maximum&#58; 1.0, minimum&#58; 0
  - 0.04
  - 0.04
  - reoptjl/models.py&#58;ElectricStorageInputs.om&#95;cost&#95;fraction&#95;of&#95;installed&#95;cost
* - ElectricStorage.optimize&#95;soc&#95;init&#95;fraction
  - BooleanField
  - unitless
  - If true, soc&#95;init&#95;fraction will not apply. Model will optimize initial SOC and constrain initial SOC = final SOC.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;ElectricStorageInputs.optimize&#95;soc&#95;init&#95;fraction
* - ElectricStorage.rectifier&#95;efficiency&#95;fraction
  - FloatField
  - unknown
  - Battery rectifier efficiency
  - 0.96
  - maximum&#58; 1.0, minimum&#58; 0
  - 0.96
  - 0.96
  - reoptjl/models.py&#58;ElectricStorageInputs.rectifier&#95;efficiency&#95;fraction
* - ElectricStorage.replace&#95;cost&#95;constant
  - FloatField
  - unknown
  - Fixed replacement cost for battery, independent of size.
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ElectricStorageInputs.replace&#95;cost&#95;constant
* - ElectricStorage.replace&#95;cost&#95;per&#95;kw
  - FloatField
  - unknown
  - Battery power capacity replacement cost at time of replacement year
  - 0.0
  - maximum&#58; 10000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ElectricStorageInputs.replace&#95;cost&#95;per&#95;kw
* - ElectricStorage.replace&#95;cost&#95;per&#95;kwh
  - FloatField
  - unknown
  - Battery energy capacity replacement cost at time of replacement year
  - 0.0
  - maximum&#58; 10000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ElectricStorageInputs.replace&#95;cost&#95;per&#95;kwh
* - ElectricStorage.size&#95;class
  - IntegerField
  - unknown
  - ElectricStorage size class. Must be an integer value between 1 and 4. Default is calculated per ratio of annual peak and average load of given load profile.
  - Not declared
  - maximum&#58; 4, minimum&#58; 1
  - No value assigned at this stage.
  - Calculated by REopt.ElectricStorage
  - reoptjl/models.py&#58;ElectricStorageInputs.size&#95;class
* - ElectricStorage.soc&#95;init&#95;fraction
  - FloatField
  - unknown
  - Battery state of charge at first hour of optimization as fraction of energy capacity.
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0
  - Settings.off&#95;grid&#95;flag = false&#58; 0.5; Settings.off&#95;grid&#95;flag = true&#58; 1.0
  - Calculated by REopt.ElectricStorage
  - reoptjl/models.py&#58;ElectricStorageInputs.soc&#95;init&#95;fraction
* - ElectricStorage.soc&#95;min&#95;applies&#95;during&#95;outages
  - BooleanField
  - unitless
  - Whether the minimum allowable battery state of charge is enforced during outages in addition to normal operations.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;ElectricStorageInputs.soc&#95;min&#95;applies&#95;during&#95;outages
* - ElectricStorage.soc&#95;min&#95;fraction
  - FloatField
  - unknown
  - Minimum allowable battery state of charge as fraction of energy capacity.
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0
  - Calculated by InputValidator.cross&#95;clean
  - Calculated by REopt.ElectricStorage
  - reoptjl/models.py&#58;ElectricStorageInputs.soc&#95;min&#95;fraction
* - ElectricStorage.total&#95;itc&#95;fraction
  - FloatField
  - unknown
  - Total investment tax credit in percent applied toward capital costs
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ElectricStorage
  - reoptjl/models.py&#58;ElectricStorageInputs.total&#95;itc&#95;fraction
* - ElectricStorage.total&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - Rebate based on installed power capacity
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ElectricStorageInputs.total&#95;rebate&#95;per&#95;kw
* - ElectricStorage.total&#95;rebate&#95;per&#95;kwh
  - FloatField
  - unknown
  - Rebate based on installed energy capacity
  - 0.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ElectricStorageInputs.total&#95;rebate&#95;per&#95;kwh
```

### Reviewed API and standalone Julia differences

```{list-table}
:header-rows: 1

* - Field
  - Effective API
  - Standalone Julia
  - Context
  - Evidence
* - ElectricStorage.max&#95;kw
  - 1000000000.0
  - 100000.0
  - Omitted input
  - storage&#45;financial&#45;omitted; battery&#45;context&#45;defaults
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
* - ElectricStorage.installed&#95;cost&#95;per&#95;kw
  - Battery cost omitted
  - After v3 validation
  - Omitted at this stage
  - storage&#45;omitted; reoptjl/validators.py&#58;InputValidator.validated&#95;input&#95;dict
* - ElectricStorage.installed&#95;cost&#95;per&#95;kw
  - Battery cost supplied explicitly
  - After v3 validation
  - 450 USD/kW
  - storage&#45;explicit; reoptjl/validators.py&#58;InputValidator.validated&#95;input&#95;dict
* - ElectricStorage.size&#95;class
  - Battery size class omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - storage&#45;financial&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricStorage.size&#95;class
  - Battery size class supplied explicitly
  - In the worker payload for Julia
  - 2
  - storage&#45;financial&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricStorage.soc&#95;min&#95;fraction
  - Optimized dispatch; minimum omitted
  - In the worker payload for Julia
  - 20.00%
  - storage&#45;load&#45;grid&#45;defaults; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricStorage.soc&#95;min&#95;fraction
  - Backup dispatch; minimum omitted
  - In the worker payload for Julia
  - 80.00%
  - storage&#45;backup&#45;default&#45;soc; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricStorage.soc&#95;min&#95;fraction
  - Off&#45;grid; minimum supplied explicitly
  - In the worker payload for Julia
  - 30.00%
  - storage&#45;load&#45;off&#45;grid&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```
