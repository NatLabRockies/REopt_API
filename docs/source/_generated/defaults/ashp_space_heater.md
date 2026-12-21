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
* - ASHPSpaceHeater.avoided&#95;capex&#95;by&#95;ashp&#95;present&#95;value
  - FloatField
  - unknown
  - net present value of avoided capital expenditures due to ASHP system being present &#91;&#36;&#93;
  - 0.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.avoided&#95;capex&#95;by&#95;ashp&#95;present&#95;value
* - ASHPSpaceHeater.back&#95;up&#95;temp&#95;threshold&#95;degF
  - FloatField
  - unknown
  - Temperature threshold below which resistive back&#45;up heater turns on &#91;Fahrenheit&#93;
  - Not declared
  - maximum&#58; 200.0, minimum&#58; &#45;275.0
  - No value assigned at this stage.
  - 10.0
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.back&#95;up&#95;temp&#95;threshold&#95;degF
* - ASHPSpaceHeater.can&#95;serve&#95;cooling
  - BooleanField
  - unitless
  - Boolean indicator if ASHP space heater can serve cooling load
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - true
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.can&#95;serve&#95;cooling
* - ASHPSpaceHeater.cooling&#95;cf&#95;reference
  - ArrayField
  - unknown
  - Reference points for ASHP space heating system cooling capac&#41;ity factor&#40;ratio of heating thermal power to rated capacity&#41;
  - &#91;&#93;
  - maximum&#58; 20.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ASHPSpaceHeater
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.cooling&#95;cf&#95;reference
* - ASHPSpaceHeater.cooling&#95;cop&#95;reference
  - ArrayField
  - unknown
  - Reference points for ASHP space heating system cooling coefficient of performance &#40;COP&#41; &#40;ratio of usable heating thermal energy produced per unit electric energy consumed&#41;
  - &#91;&#93;
  - maximum&#58; 20.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ASHPSpaceHeater
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.cooling&#95;cop&#95;reference
* - ASHPSpaceHeater.cooling&#95;reference&#95;temps&#95;degF
  - ArrayField
  - unknown
  - Reference temperatures for ASHP space heating system's cooling COP and CF
  - &#91;&#93;
  - maximum&#58; 200.0, minimum&#58; &#45;275
  - No value assigned at this stage.
  - Calculated by REopt.ASHPSpaceHeater
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.cooling&#95;reference&#95;temps&#95;degF
* - ASHPSpaceHeater.force&#95;dispatch
  - BooleanField
  - unitless
  - Boolean indicator that ASHP space heater outputs either maximum capacity or site load if true
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.force&#95;dispatch
* - ASHPSpaceHeater.force&#95;into&#95;system
  - BooleanField
  - unitless
  - Boolean indicator if ASHP space heater serves compatible thermal loads exclusively in optimized scenario
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - false
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.force&#95;into&#95;system
* - ASHPSpaceHeater.heating&#95;cf&#95;reference
  - ArrayField
  - unknown
  - Reference points for ASHP space heating system heating capac&#41;ity factor&#40;ratio of heating thermal power to rated capacity&#41;
  - &#91;&#93;
  - maximum&#58; 20.0, minimum&#58; 0
  - No value assigned at this stage.
  - &#91;0.38, 0.64, 1.0, 1.4&#93;
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.heating&#95;cf&#95;reference
* - ASHPSpaceHeater.heating&#95;cop&#95;reference
  - ArrayField
  - unknown
  - Reference points for ASHP space heating system heating coefficient of performance &#40;COP&#41; &#40;ratio of usable heating thermal energy produced per unit electric energy consumed&#41;
  - &#91;&#93;
  - maximum&#58; 20.0, minimum&#58; 0
  - No value assigned at this stage.
  - &#91;1.5, 2.3, 3.3, 4.5&#93;
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.heating&#95;cop&#95;reference
* - ASHPSpaceHeater.heating&#95;reference&#95;temps&#95;degF
  - ArrayField
  - unknown
  - Reference temperatures for ASHP space heating system's heating COP and CF
  - &#91;&#93;
  - maximum&#58; 200.0, minimum&#58; &#45;275
  - No value assigned at this stage.
  - &#91;&#45;5.0, 17.0, 47.0, 80.0&#93;
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.heating&#95;reference&#95;temps&#95;degF
* - ASHPSpaceHeater.installed&#95;cost&#95;per&#95;ton
  - FloatField
  - unknown
  - Thermal power&#45;based cost of ASHP space heater &#91;&#36;/ton&#93; &#40;3.5 ton to 1 kWt&#41;
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - 2250
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.installed&#95;cost&#95;per&#95;ton
* - ASHPSpaceHeater.macrs&#95;bonus&#95;fraction
  - FloatField
  - unknown
  - Percent of upfront project costs to depreciate in year one in addition to scheduled depreciation
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - 0.0
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.macrs&#95;bonus&#95;fraction
* - ASHPSpaceHeater.macrs&#95;option&#95;years
  - IntegerField
  - unknown
  - Duration over which accelerated depreciation will occur. Set to zero to disable
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - No value assigned at this stage.
  - 0
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.macrs&#95;option&#95;years
* - ASHPSpaceHeater.max&#95;ton
  - FloatField
  - unknown
  - Maximum thermal power size constraint for optimization &#91;ton&#93;
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ASHPSpaceHeater
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.max&#95;ton
* - ASHPSpaceHeater.min&#95;allowable&#95;peak&#95;capacity&#95;fraction
  - FloatField
  - unknown
  - Minimum nonzero thermal power as a fucniton of coincident peak load &#45; constraint for optimization &#91;ton&#93;
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0
  - Calculated by ASHPSpaceHeaterInputs.clean
  - Transformed input; no standalone default asserted. Evidence&#58; ashp&#45;space&#45;custom&#45;curves.
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.min&#95;allowable&#95;peak&#95;capacity&#95;fraction
* - ASHPSpaceHeater.min&#95;allowable&#95;ton
  - FloatField
  - unknown
  - Minimum nonzero thermal power size constraint for optimization &#91;ton&#93;
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; ashp&#45;space&#45;no&#45;cooling.
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.min&#95;allowable&#95;ton
* - ASHPSpaceHeater.min&#95;ton
  - FloatField
  - unknown
  - Minimum thermal power size constraint for optimization &#91;ton&#93;
  - 0.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 0.0
  - Transformed input; no standalone default asserted. Evidence&#58; ashp&#45;space&#45;custom&#45;curves.
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.min&#95;ton
* - ASHPSpaceHeater.om&#95;cost&#95;per&#95;ton
  - FloatField
  - unknown
  - Thermal power&#45;based cost of ASHP space heater &#91;&#36;/ton&#93; &#40;3.5 ton to 1 kWt&#41;
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ASHPSpaceHeater
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.om&#95;cost&#95;per&#95;ton
* - ASHPSpaceHeater.sizing&#95;factor
  - FloatField
  - unknown
  - Size of system relative to max dispatch output &#91;fraction&#93;
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Calculated by REopt.ASHPSpaceHeater
  - reoptjl/models.py&#58;ASHPSpaceHeaterInputs.sizing&#95;factor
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
* - ASHPSpaceHeater.min&#95;allowable&#95;peak&#95;capacity&#95;fraction
  - Neither minimum supplied
  - In the worker payload for Julia
  - 25.00%
  - ashp&#45;site&#45;defaults; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ASHPSpaceHeater.min&#95;allowable&#95;peak&#95;capacity&#95;fraction
  - Absolute minimum supplied instead
  - In the worker payload for Julia
  - Omitted at this stage
  - ashp&#45;alternate&#45;minimum; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ASHPSpaceHeater.min&#95;allowable&#95;peak&#95;capacity&#95;fraction
  - Peak capacity fraction supplied explicitly
  - In the worker payload for Julia
  - 40.00%
  - ashp&#45;site&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```
