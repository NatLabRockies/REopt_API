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
* - PV.acres&#95;per&#95;kw
  - FloatField
  - unknown
  - The acres per kW&#45;DC for ground&#45;mount PV systems in acres per kW, accounting for setbacks, row spacing, etc. The recommended PV system size is constrained based on the sum of land area available, assuming the ground&#45;mount power density specified here, and roofspace available, assuming the specified rooftop power density.
  - 0.006
  - maximum&#58; 10, minimum&#58; 0
  - 0.006
  - 0.006
  - reoptjl/models.py&#58;PVInputs.acres&#95;per&#95;kw
* - PV.array&#95;type
  - IntegerField
  - unknown
  - PV Watts array type &#40;0&#58; Ground Mount Fixed &#40;Open Rack&#41;; 1&#58; Rooftop, Fixed; 2&#58; Ground Mount 1&#45;Axis Tracking; 3 &#58; 1&#45;Axis Backtracking; 4&#58; Ground Mount, 2&#45;Axis Tracking&#41;
  - 1
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - 1
  - 1
  - reoptjl/models.py&#58;PVInputs.array&#95;type
* - PV.azimuth
  - FloatField
  - unknown
  - PV azimuth angle
  - Not declared
  - maximum&#58; 360, minimum&#58; 0
  - Calculated by InputValidator.cross&#95;clean
  - Calculated by REopt.PV
  - reoptjl/models.py&#58;PVInputs.azimuth
* - PV.can&#95;curtail
  - BooleanField
  - unitless
  - True/False for if technology has the ability to curtail energy production.
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;PVInputs.can&#95;curtail
* - PV.can&#95;export&#95;beyond&#95;nem&#95;limit
  - BooleanField
  - unitless
  - True/False for if technology can export energy beyond the annual site load &#40;and be compensated for that energy at the export&#95;rate&#95;beyond&#95;net&#95;metering&#95;limit&#41;.Note that if off&#45;grid is true, can&#95;export&#95;beyond&#95;nem&#95;limit is always set to False.
  - true
  - Not declared
  - Settings.off&#95;grid&#95;flag = false&#58; true; Settings.off&#95;grid&#95;flag = true&#58; false
  - Calculated by REopt.PV
  - reoptjl/models.py&#58;PVInputs.can&#95;export&#95;beyond&#95;nem&#95;limit
* - PV.can&#95;net&#95;meter
  - BooleanField
  - unitless
  - True/False for if technology has option to participate in net metering agreement with utility. Note that a technology can only participate in either net metering or wholesale rates &#40;not both&#41;.Note that if off&#45;grid is true, net metering is always set to False.
  - true
  - Not declared
  - Settings.off&#95;grid&#95;flag = false&#58; true; Settings.off&#95;grid&#95;flag = true&#58; false
  - Calculated by REopt.PV
  - reoptjl/models.py&#58;PVInputs.can&#95;net&#95;meter
* - PV.can&#95;wholesale
  - BooleanField
  - unitless
  - True/False for if technology has option to export energy that is compensated at the wholesale&#95;rate. Note that a technology can only participate in either net metering or wholesale rates &#40;not both&#41;.Note that if off&#45;grid is true, can&#95;wholesale is always set to False.
  - true
  - Not declared
  - Settings.off&#95;grid&#95;flag = false&#58; true; Settings.off&#95;grid&#95;flag = true&#58; false
  - Calculated by REopt.PV
  - reoptjl/models.py&#58;PVInputs.can&#95;wholesale
* - PV.dc&#95;ac&#95;ratio
  - FloatField
  - unknown
  - PV DC&#45;AC ratio
  - 1.2
  - maximum&#58; 2, minimum&#58; 0
  - 1.2
  - 1.2
  - reoptjl/models.py&#58;PVInputs.dc&#95;ac&#95;ratio
* - PV.degradation&#95;fraction
  - FloatField
  - unknown
  - Annual rate of degradation in PV energy production
  - 0.005
  - maximum&#58; 1, minimum&#58; 0
  - 0.005
  - 0.005
  - reoptjl/models.py&#58;PVInputs.degradation&#95;fraction
* - PV.existing&#95;kw
  - FloatField
  - unknown
  - Existing PV size
  - 0
  - maximum&#58; 100000.0, minimum&#58; 0
  - 0
  - 0
  - reoptjl/models.py&#58;PVInputs.existing&#95;kw
* - PV.federal&#95;itc&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs that are credited towards federal taxes
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.PV
  - reoptjl/models.py&#58;PVInputs.federal&#95;itc&#95;fraction
* - PV.federal&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - Federal rebates based on installed capacity
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;PVInputs.federal&#95;rebate&#95;per&#95;kw
* - PV.gcr
  - FloatField
  - unknown
  - PV ground cover ratio &#40;photovoltaic array area &#58; total ground area&#41;.
  - 0.4
  - maximum&#58; 0.99, minimum&#58; 0.01
  - 0.4
  - 0.4
  - reoptjl/models.py&#58;PVInputs.gcr
* - PV.installed&#95;cost&#95;per&#95;kw
  - FloatField
  - USD/kW
  - Installed PV cost in &#36;/kW
  - Not declared
  - maximum&#58; 100000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.PV
  - reoptjl/models.py&#58;PVInputs.installed&#95;cost&#95;per&#95;kw
* - PV.inv&#95;eff
  - FloatField
  - unknown
  - PV inverter efficiency
  - 0.96
  - maximum&#58; 0.995, minimum&#58; 0.9
  - 0.96
  - 0.96
  - reoptjl/models.py&#58;PVInputs.inv&#95;eff
* - PV.kw&#95;per&#95;square&#95;foot
  - FloatField
  - unknown
  - The installed power density for rooftop PV systems in kW per square foot, accounting for setbacks, row spacing, etc. The recommended PV system size is constrained based on the sum of land area available, assuming the specified ground&#45;mount power density, and roofspace available, assuming the rooftop power density specified here.
  - 0.01
  - maximum&#58; 10, minimum&#58; 0
  - 0.01
  - 0.01
  - reoptjl/models.py&#58;PVInputs.kw&#95;per&#95;square&#95;foot
* - PV.location
  - TextField
  - unknown
  - Where PV can be deployed. One of &#91;roof, ground, both&#93; with default as both.
  - "both"
  - Not declared
  - "both"
  - "both"
  - reoptjl/models.py&#58;PVInputs.location
* - PV.losses
  - FloatField
  - unknown
  - PV system performance losses
  - 0.14
  - maximum&#58; 0.99, minimum&#58; 0
  - 0.14
  - 0.14
  - reoptjl/models.py&#58;PVInputs.losses
* - PV.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.PV
  - reoptjl/models.py&#58;PVInputs.macrs&#95;bonus&#95;fraction
* - PV.macrs&#95;itc&#95;reduction
  - FloatField
  - unknown
  - Percent of the ITC value by which depreciable basis is reduced
  - 0.5
  - maximum&#58; 1, minimum&#58; 0
  - 0.5
  - 0.5
  - reoptjl/models.py&#58;PVInputs.macrs&#95;itc&#95;reduction
* - PV.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - No value assigned at this stage.
  - Calculated by REopt.PV
  - reoptjl/models.py&#58;PVInputs.macrs&#95;option&#95;years
* - PV.max&#95;kw
  - FloatField
  - unknown
  - Maximum PV size constraint for optimization &#40;upper bound on additional capacity beyond existing&#95;kw&#41;. Set to zero to disable PV
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000000.0
  - 1000000000.0
  - reoptjl/models.py&#58;PVInputs.max&#95;kw
* - PV.min&#95;kw
  - FloatField
  - unknown
  - Minimum PV size constraint for optimization &#40;lower bound on additional capacity beyond existing&#95;kw&#41;.
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0
  - reoptjl/models.py&#58;PVInputs.min&#95;kw
* - PV.module&#95;type
  - IntegerField
  - unknown
  - PV module type &#40;0&#58; Standard; 1&#58; Premium; 2&#58; Thin Film&#41;
  - 0
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - 0
  - 0
  - reoptjl/models.py&#58;PVInputs.module&#95;type
* - PV.name
  - TextField
  - unknown
  - PV description for distinguishing between multiple PV models
  - "PV"
  - Not declared
  - "PV"
  - "PV"
  - reoptjl/models.py&#58;PVInputs.name
* - PV.om&#95;cost&#95;per&#95;kw
  - FloatField
  - unknown
  - Annual PV operations and maintenance costs in &#36;/kW
  - Not declared
  - maximum&#58; 1000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.PV
  - reoptjl/models.py&#58;PVInputs.om&#95;cost&#95;per&#95;kw
* - PV.operating&#95;reserve&#95;required&#95;fraction
  - FloatField
  - unknown
  - Only applicable when off&#95;grid&#95;flag=True; defaults to 0.25 &#40;25 pct&#41; for off&#45;grid scenarios and fixed at 0 otherwise.Required operating reserves applied to each timestep as a fraction of PV generation serving load in that timestep.
  - Not declared
  - maximum&#58; 1.0, minimum&#58; 0
  - Settings.off&#95;grid&#95;flag = false&#58; 0.0; Settings.off&#95;grid&#95;flag = true&#58; 0.25
  - Calculated by REopt.PV
  - reoptjl/models.py&#58;PVInputs.operating&#95;reserve&#95;required&#95;fraction
* - PV.outage&#95;production&#95;fraction
  - FloatField
  - unknown
  - Fraction of production available during outages. Only applies with multiple outage modeling using inputs outage&#95;start&#95;time&#95;steps and outage&#95;durations.
  - 1.0
  - maximum&#58; 1.0, minimum&#58; 0
  - 1.0
  - 1.0
  - reoptjl/models.py&#58;PVInputs.outage&#95;production&#95;fraction
* - PV.production&#95;factor&#95;series
  - ArrayField
  - unknown
  - Optional user&#45;defined production factors. Must be normalized to units of kW&#45;AC/kW&#45;DC nameplate, representing the AC power &#40;kW&#41; output per 1 kW&#45;DC of system capacity in each time step. The series must be one year &#40;January through December&#41; of hourly, 30&#45;minute, or 15&#45;minute PV generation data.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;PVInputs.production&#95;factor&#95;series
* - PV.production&#95;incentive&#95;max&#95;benefit
  - FloatField
  - unknown
  - Maximum annual value in present terms of production&#45;based incentives
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000000.0
  - 1000000000.0
  - reoptjl/models.py&#58;PVInputs.production&#95;incentive&#95;max&#95;benefit
* - PV.production&#95;incentive&#95;max&#95;kw
  - FloatField
  - unknown
  - Maximum system size eligible for production&#45;based incentive
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000000.0
  - 1000000000.0
  - reoptjl/models.py&#58;PVInputs.production&#95;incentive&#95;max&#95;kw
* - PV.production&#95;incentive&#95;per&#95;kwh
  - FloatField
  - unknown
  - Production&#45;based incentive value
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;PVInputs.production&#95;incentive&#95;per&#95;kwh
* - PV.production&#95;incentive&#95;years
  - IntegerField
  - unknown
  - Duration of production&#45;based incentives from installation date
  - 1
  - maximum&#58; 100, minimum&#58; 0
  - 1
  - 1
  - reoptjl/models.py&#58;PVInputs.production&#95;incentive&#95;years
* - PV.radius
  - IntegerField
  - unknown
  - Radius, in miles, to use when searching for the closest climate data station. Use zero to use the closest station regardless of the distance.
  - 0
  - maximum&#58; 2147483647, minimum&#58; 0
  - 0
  - 0
  - reoptjl/models.py&#58;PVInputs.radius
* - PV.size&#95;class
  - IntegerField
  - unknown
  - PV size class. Must be an integer value between 1 and 5. Default is 2, representing commercial&#45;scale
  - Not declared
  - maximum&#58; 5, minimum&#58; 1
  - No value assigned at this stage.
  - Calculated by REopt.PV
  - reoptjl/models.py&#58;PVInputs.size&#95;class
* - PV.state&#95;ibi&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs offset by state incentives
  - 0
  - maximum&#58; 1, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;PVInputs.state&#95;ibi&#95;fraction
* - PV.state&#95;ibi&#95;max
  - FloatField
  - unknown
  - Maximum dollar value of state percentage&#45;based capital cost incentive
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;PVInputs.state&#95;ibi&#95;max
* - PV.state&#95;rebate&#95;max
  - FloatField
  - unknown
  - Maximum state rebate
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;PVInputs.state&#95;rebate&#95;max
* - PV.state&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - State rebate based on installed capacity
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;PVInputs.state&#95;rebate&#95;per&#95;kw
* - PV.tilt
  - FloatField
  - degrees
  - PV system tilt angle. Default tilt is 20 degrees for fixed arrays &#40;rooftop or ground&#45;mounted&#41; and 0 degrees for axis&#45;tracking systems.
  - Not declared
  - maximum&#58; 90, minimum&#58; 0
  - PV.array&#95;type = 0&#58; 20.0; PV.array&#95;type = 1&#58; 20.0; PV.array&#95;type = 2&#58; 0.0; PV.array&#95;type = 3&#58; 0.0; PV.array&#95;type = 4&#58; 0.0
  - PV.array&#95;type = 0&#58; 20; PV.array&#95;type = 1&#58; 20; PV.array&#95;type = 2&#58; 0; PV.array&#95;type = 3&#58; 0; PV.array&#95;type = 4&#58; 0
  - reoptjl/models.py&#58;PVInputs.tilt
* - PV.utility&#95;ibi&#95;fraction
  - FloatField
  - unknown
  - Percentage of capital costs offset by utility incentives
  - 0
  - maximum&#58; 1, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;PVInputs.utility&#95;ibi&#95;fraction
* - PV.utility&#95;ibi&#95;max
  - FloatField
  - unknown
  - Maximum dollar value of utility percentage&#45;based capital cost incentive
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;PVInputs.utility&#95;ibi&#95;max
* - PV.utility&#95;rebate&#95;max
  - FloatField
  - unknown
  - Maximum utility rebate
  - 10000000000.0
  - maximum&#58; 10000000000.0, minimum&#58; 0
  - 10000000000.0
  - 10000000000.0
  - reoptjl/models.py&#58;PVInputs.utility&#95;rebate&#95;max
* - PV.utility&#95;rebate&#95;per&#95;kw
  - FloatField
  - unknown
  - Utility rebate based on installed capacity
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0.0
  - reoptjl/models.py&#58;PVInputs.utility&#95;rebate&#95;per&#95;kw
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
* - PV.azimuth
  - Southern latitude; azimuth omitted
  - In the worker payload for Julia
  - 0 degrees
  - pv&#45;fixed&#45;ground&#45;south; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - PV.azimuth
  - Equator; azimuth omitted
  - In the worker payload for Julia
  - 180 degrees
  - pv&#45;fixed&#45;rooftop&#45;equator; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - PV.azimuth
  - Azimuth supplied explicitly
  - In the worker payload for Julia
  - 90 degrees
  - renewables&#45;grid&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - PV.installed&#95;cost&#95;per&#95;kw
  - Installed cost omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - generation&#45;scalar&#45;defaults; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - PV.installed&#95;cost&#95;per&#95;kw
  - Installed cost supplied explicitly
  - In the worker payload for Julia
  - 1,800 USD/kW
  - generation&#45;scalar&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - PV.name
  - Single PV object; name omitted
  - In the worker payload for Julia
  - "PV"
  - meta&#45;and&#45;renewables&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - PV.name
  - Single PV object; name explicitly empty
  - In the worker payload for Julia
  - Omitted at this stage
  - pv&#45;empty&#45;name; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - PV.operating&#95;reserve&#95;required&#95;fraction
  - Grid&#45;connected; 10% supplied but overridden
  - After v3 validation
  - 0.00%
  - pv&#45;grid; reoptjl/validators.py&#58;InputValidator.cross&#95;clean
* - PV.operating&#95;reserve&#95;required&#95;fraction
  - Off&#45;grid fixed array; reserve fraction omitted
  - After v3 validation
  - 25.00%
  - pv&#45;off&#45;grid; reoptjl/validators.py&#58;InputValidator.cross&#95;clean
* - PV.operating&#95;reserve&#95;required&#95;fraction
  - Off&#45;grid tracking array; 10% supplied explicitly
  - After v3 validation
  - 10.00%
  - pv&#45;off&#45;grid; reoptjl/validators.py&#58;InputValidator.cross&#95;clean
* - PV.tilt
  - Fixed rooftop array; tilt omitted
  - After v3 validation
  - 20 degrees
  - pv&#45;grid; reoptjl/validators.py&#58;InputValidator.cross&#95;clean
* - PV.tilt
  - Named tracking array; tilt omitted
  - After v3 validation
  - 0 degrees
  - pv&#45;off&#45;grid; reoptjl/validators.py&#58;InputValidator.cross&#95;clean
* - PV.tilt
  - Tilt supplied explicitly
  - After v3 validation
  - 15 degrees
  - pv&#45;explicit&#45;tilt; reoptjl/validators.py&#58;InputValidator.cross&#95;clean
```
