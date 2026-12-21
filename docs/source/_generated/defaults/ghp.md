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
* - GHP.aux&#95;cooler&#95;installed&#95;cost&#95;per&#95;ton
  - FloatField
  - unknown
  - Installed cost of auxiliary cooler &#40;e.g. cooling tower&#41; for hybrid ghx in &#36;/ton based on peak thermal production
  - 400.0
  - maximum&#58; 1000000.0, minimum&#58; 1.0
  - 400.0
  - 400.0
  - reoptjl/models.py&#58;GHPInputs.aux&#95;cooler&#95;installed&#95;cost&#95;per&#95;ton
* - GHP.aux&#95;heater&#95;installed&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hr
  - FloatField
  - unknown
  - Installed cost of auxiliary heater for hybrid ghx in &#36;/MMBtu/hr based on peak thermal production.
  - 26000.0
  - maximum&#58; 1000000.0, minimum&#58; 1.0
  - 26000.0
  - 26000.0
  - reoptjl/models.py&#58;GHPInputs.aux&#95;heater&#95;installed&#95;cost&#95;per&#95;mmbtu&#95;per&#95;hr
* - GHP.aux&#95;heater&#95;type
  - TextField
  - unknown
  - This field only accepts "electric" as the auxillary heater type. User does not need to provide this information.
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - "electric"
  - reoptjl/models.py&#58;GHPInputs.aux&#95;heater&#95;type
* - GHP.aux&#95;unit&#95;capacity&#95;sizing&#95;factor&#95;on&#95;peak&#95;load
  - FloatField
  - unknown
  - Factor on peak heating and cooling load served by the auxiliary heater/cooler used for determining heater/cooler installed capacity
  - 1.2
  - maximum&#58; 5.0, minimum&#58; 1.0
  - 1.2
  - 1.2
  - reoptjl/models.py&#58;GHPInputs.aux&#95;unit&#95;capacity&#95;sizing&#95;factor&#95;on&#95;peak&#95;load
* - GHP.avoided&#95;capex&#95;by&#95;ghp&#95;present&#95;value
  - FloatField
  - unknown
  - Expected cost of HVAC upgrades avoided due to GHP tech over Financial.analysis&#95;years
  - 0.0
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;GHPInputs.avoided&#95;capex&#95;by&#95;ghp&#95;present&#95;value
* - GHP.building&#95;sqft
  - FloatField
  - unknown
  - Building square footage for GHP/HVAC cost calculations
  - Required in field metadata
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - Required in the applicable context.
  - Transformed input; no standalone default asserted. Evidence&#58; ghp&#45;constructor&#45;federal&#45;wwhp.
  - reoptjl/models.py&#58;GHPInputs.building&#95;sqft
* - GHP.can&#95;serve&#95;dhw
  - BooleanField
  - unitless
  - If GHP can serve the domestic hot water &#40;DHW&#41; portion of the heating load
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;GHPInputs.can&#95;serve&#95;dhw
* - GHP.can&#95;serve&#95;process&#95;heat
  - BooleanField
  - unitless
  - Boolean indicator if GHP can serve process heat load
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;GHPInputs.can&#95;serve&#95;process&#95;heat
* - GHP.can&#95;serve&#95;space&#95;heating
  - BooleanField
  - unitless
  - Boolean indicator if GHP can serve space heating load
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;GHPInputs.can&#95;serve&#95;space&#95;heating
* - GHP.cooling&#95;efficiency&#95;thermal&#95;factor
  - FloatField
  - unknown
  - Cooling efficiency factor &#40;annual average&#41; to account for reduced cooling thermal load from GHP retrofit &#40;e.g. reduced reheat&#41;
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.001
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; ghp&#45;constructor&#45;federal&#45;wwhp.
  - reoptjl/models.py&#58;GHPInputs.cooling&#95;efficiency&#95;thermal&#95;factor
* - GHP.federal&#95;itc&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs that are credited towards federal taxes
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.GHP
  - reoptjl/models.py&#58;GHPInputs.federal&#95;itc&#95;fraction
* - GHP.federal&#95;rebate&#95;per&#95;ton
  - FloatField
  - unknown
  - Federal rebates based on installed capacity of heat pumps
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;GHPInputs.federal&#95;rebate&#95;per&#95;ton
* - GHP.ghpghx&#95;inputs
  - ArrayField
  - unknown
  - GhpGhx.jl inputs/POST to ghpghx app
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; ghp&#45;scenario&#45;size&#45;from&#45;exchanger&#45;inputs.
  - reoptjl/models.py&#58;GHPInputs.ghpghx&#95;inputs
* - GHP.ghpghx&#95;response&#95;uuids
  - ArrayField
  - unknown
  - List of ghp&#95;uuid's &#40;like run&#95;uuid for REopt&#41; from ghpghx app, used to get GhpGhx.jl run data
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - API only&#58; GHPInputs.clean in reoptjl/models.py resolves stored responses and clears the UUIDs before worker serialization; the pinned Julia constructor receives responses, not API database identifiers.
  - reoptjl/models.py&#58;GHPInputs.ghpghx&#95;response&#95;uuids
* - GHP.ghpghx&#95;responses
  - ArrayField
  - unknown
  - ghpghx app response&#40;s&#41; to re&#45;use a previous GhpGhx.jl run without relying on a database entry
  - &#91;&#93;
  - Not declared
  - Calculated by GHPInputs.clean
  - Transformed input; no standalone default asserted. Evidence&#58; ghp&#45;constructor&#45;commercial&#45;wshp, ghp&#45;constructor&#45;federal&#45;wwhp.
  - reoptjl/models.py&#58;GHPInputs.ghpghx&#95;responses
* - GHP.ghx&#95;only&#95;capital&#95;cost
  - IntegerField
  - unknown
  - Capital cost of geothermal heat exchanger which is calculated by REopt automatically. User does not need to provide this input.
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 1
  - No value assigned at this stage.
  - Calculated by REopt.GHP
  - reoptjl/models.py&#58;GHPInputs.ghx&#95;only&#95;capital&#95;cost
* - GHP.ghx&#95;useful&#95;life&#95;years
  - IntegerField
  - unknown
  - Lifetime of geothermal heat exchanger being modeled in years. This is used to calculate residual value at end of REopt analysis period. If this value is less than Financial.analysis&#95;years, its set to Financial.analysis&#95;years.
  - 50
  - maximum&#58; 75, minimum&#58; 1
  - Calculated by InputValidator.cross&#95;clean
  - 50
  - reoptjl/models.py&#58;GHPInputs.ghx&#95;useful&#95;life&#95;years
* - GHP.heatpump&#95;capacity&#95;sizing&#95;factor&#95;on&#95;peak&#95;load
  - FloatField
  - unknown
  - Factor on peak heating and cooling load served by GHP used for determining GHP installed capacity
  - 1.1
  - maximum&#58; 5.0, minimum&#58; 1.0
  - 1.1
  - 1.1
  - reoptjl/models.py&#58;GHPInputs.heatpump&#95;capacity&#95;sizing&#95;factor&#95;on&#95;peak&#95;load
* - GHP.installed&#95;cost&#95;building&#95;hydronic&#95;loop&#95;per&#95;sqft
  - FloatField
  - unknown
  - Installed cost of the building hydronic loop per floor space of the site
  - 1.7
  - maximum&#58; 100.0, minimum&#58; 0.0
  - 1.7
  - 1.7
  - reoptjl/models.py&#58;GHPInputs.installed&#95;cost&#95;building&#95;hydronic&#95;loop&#95;per&#95;sqft
* - GHP.installed&#95;cost&#95;ghx&#95;per&#95;ft
  - FloatField
  - unknown
  - Installed cost of the ground heat exchanger &#40;GHX&#41; in &#36;/ft of vertical piping
  - 14.0
  - maximum&#58; 100.0, minimum&#58; 0.0
  - 14.0
  - 14.0
  - reoptjl/models.py&#58;GHPInputs.installed&#95;cost&#95;ghx&#95;per&#95;ft
* - GHP.installed&#95;cost&#95;heatpump&#95;per&#95;ton
  - FloatField
  - unknown
  - Installed heating heat pump cost in &#36;/ton &#40;based on peak coincident cooling&#43;heating thermal load&#41;
  - 1075.0
  - maximum&#58; 100000.0, minimum&#58; 0
  - 1075.0
  - 1075.0
  - reoptjl/models.py&#58;GHPInputs.installed&#95;cost&#95;heatpump&#95;per&#95;ton
* - GHP.installed&#95;cost&#95;wwhp&#95;cooling&#95;pump&#95;per&#95;ton
  - FloatField
  - unknown
  - Installed WWHP cooling heat pump cost in &#36;/ton &#40;based on peak cooling thermal load&#41;
  - 700.0
  - maximum&#58; 100000.0, minimum&#58; 0
  - 700.0
  - 700.0
  - reoptjl/models.py&#58;GHPInputs.installed&#95;cost&#95;wwhp&#95;cooling&#95;pump&#95;per&#95;ton
* - GHP.installed&#95;cost&#95;wwhp&#95;heating&#95;pump&#95;per&#95;ton
  - FloatField
  - unknown
  - Installed WWHP heating heat pump cost in &#36;/ton &#40;based on peak heating thermal load&#41;
  - 700.0
  - maximum&#58; 100000.0, minimum&#58; 0
  - 700.0
  - 700.0
  - reoptjl/models.py&#58;GHPInputs.installed&#95;cost&#95;wwhp&#95;heating&#95;pump&#95;per&#95;ton
* - GHP.load&#95;served&#95;by&#95;ghp
  - TextField
  - unknown
  - How to split between load served by GHP and load served by backup system
  - "nonpeak"
  - Not declared
  - "nonpeak"
  - "nonpeak"
  - reoptjl/models.py&#58;GHPInputs.load&#95;served&#95;by&#95;ghp
* - GHP.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.GHP
  - reoptjl/models.py&#58;GHPInputs.macrs&#95;bonus&#95;fraction
* - GHP.macrs&#95;itc&#95;reduction
  - FloatField
  - unknown
  - Percent of the ITC value by which depreciable basis is reduced
  - 0.5
  - maximum&#58; 1, minimum&#58; 0
  - 0.5
  - 0.5
  - reoptjl/models.py&#58;GHPInputs.macrs&#95;itc&#95;reduction
* - GHP.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - No value assigned at this stage.
  - Calculated by REopt.GHP
  - reoptjl/models.py&#58;GHPInputs.macrs&#95;option&#95;years
* - GHP.max&#95;number&#95;of&#95;boreholes
  - FloatField
  - unknown
  - Maximum number of boreholes for GHX
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - 10000000000.0
  - reoptjl/models.py&#58;GHPInputs.max&#95;number&#95;of&#95;boreholes
* - GHP.max&#95;ton
  - FloatField
  - unknown
  - Maximum thermal power size constraint for GHP &#91;ton&#93;
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - 10000000000.0
  - reoptjl/models.py&#58;GHPInputs.max&#95;ton
* - GHP.om&#95;cost&#95;per&#95;sqft&#95;year
  - FloatField
  - unknown
  - Annual GHP incremental operations and maintenance costs in &#36;/ft^2&#45;building/year
  - &#45;0.51
  - maximum&#58; 100.0, minimum&#58; &#45;100.0
  - &#45;0.51
  - &#45;0.51
  - reoptjl/models.py&#58;GHPInputs.om&#95;cost&#95;per&#95;sqft&#95;year
* - GHP.require&#95;ghp&#95;purchase
  - BooleanField
  - unitless
  - Force one of the considered GHP design options.
  - false
  - Not declared
  - false
  - Transformed input; no standalone default asserted. Evidence&#58; ghp&#45;constructor&#45;federal&#45;wwhp.
  - reoptjl/models.py&#58;GHPInputs.require&#95;ghp&#95;purchase
* - GHP.space&#95;heating&#95;efficiency&#95;thermal&#95;factor
  - FloatField
  - unknown
  - Heating efficiency factor &#40;annual average&#41; to account for reduced space heating thermal load from GHP retrofit &#40;e.g. reduced reheat&#41;
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0.001
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; ghp&#45;constructor&#45;federal&#45;wwhp.
  - reoptjl/models.py&#58;GHPInputs.space&#95;heating&#95;efficiency&#95;thermal&#95;factor
* - GHP.state&#95;ibi&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs offset by state incentives
  - 0
  - maximum&#58; 1, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;GHPInputs.state&#95;ibi&#95;fraction
* - GHP.state&#95;ibi&#95;max
  - FloatField
  - unknown
  - Maximum dollar value of state percentage&#45;based capital cost incentive
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;GHPInputs.state&#95;ibi&#95;max
* - GHP.state&#95;rebate&#95;max
  - FloatField
  - unknown
  - Maximum state rebate
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;GHPInputs.state&#95;rebate&#95;max
* - GHP.state&#95;rebate&#95;per&#95;ton
  - FloatField
  - unknown
  - State rebate based on installed capacity of heat pumps
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;GHPInputs.state&#95;rebate&#95;per&#95;ton
* - GHP.utility&#95;ibi&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs offset by utility incentives
  - 0
  - maximum&#58; 1, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;GHPInputs.utility&#95;ibi&#95;fraction
* - GHP.utility&#95;ibi&#95;max
  - FloatField
  - unknown
  - Maximum dollar value of utility percentage&#45;based capital cost incentive
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;GHPInputs.utility&#95;ibi&#95;max
* - GHP.utility&#95;rebate&#95;max
  - FloatField
  - unknown
  - Maximum utility rebate
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;GHPInputs.utility&#95;rebate&#95;max
* - GHP.utility&#95;rebate&#95;per&#95;ton
  - FloatField
  - unknown
  - Utility rebate based on installed capacity of heat pumps
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;GHPInputs.utility&#95;rebate&#95;per&#95;ton
```

- **Deferred pending verification:** is&#95;ghx&#95;hybrid. Omit from the generated reference until v3 acceptance and forwarding are verified.

### Verified effective-value examples

These rows describe tested scenarios only. Omitted from a worker payload does not mean Julia assigns no default. A missing example is not evidence that a field has no default.

```{list-table}
:header-rows: 1

* - Field
  - Scenario
  - Stage
  - Observed result
  - Probe and source
* - GHP.ghpghx&#95;response&#95;uuids
  - A stored response UUID supplied; the worker reads the response and drops the UUID input
  - In the worker payload for Julia
  - Omitted at this stage
  - ghp&#45;exchanger&#45;response&#45;from&#45;database; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - GHP.ghx&#95;useful&#95;life&#95;years
  - Useful life omitted; standard analysis period
  - In the worker payload for Julia
  - 50
  - heat&#45;tech&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - GHP.ghx&#95;useful&#95;life&#95;years
  - Useful life omitted; 60&#45;year financial analysis period
  - In the worker payload for Julia
  - 60
  - ghp&#45;lifetime&#45;omitted&#45;longer&#45;analysis; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - GHP.ghx&#95;useful&#95;life&#95;years
  - 30&#45;year useful life supplied; 40&#45;year financial analysis period
  - In the worker payload for Julia
  - 40
  - ghp&#45;lifetime&#45;explicit&#45;shorter&#45;analysis; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```

The stored-response probe used a synthetic exchanger record in a disposable database. It verified the handoff, not exchanger sizing or simulation results.
