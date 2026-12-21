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
* - ExistingChiller.cop
  - FloatField
  - unknown
  - Existing electric chiller system coefficient of performance &#40;COP&#41; &#40;ratio of usable cooling thermal energy produced per unit electric energy consumed&#41;
  - Not declared
  - maximum&#58; 20, minimum&#58; 0.01
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;ExistingChillerInputs.cop
* - ExistingChiller.installed&#95;cost&#95;dollars
  - FloatField
  - unknown
  - Cost incurred in BAU scenario, as well as Optimal if needed still, in dollars
  - 0.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 0.0
  - 0.0
  - reoptjl/models.py&#58;ExistingChillerInputs.installed&#95;cost&#95;dollars
* - ExistingChiller.installed&#95;cost&#95;per&#95;ton
  - FloatField
  - unknown
  - Thermal power capacity&#45;based cost incurred in BAU and only based on what's needed in Optimal scenario
  - 0.0
  - maximum&#58; 100000000.0, minimum&#58; 0
  - 0.0
  - Transformed input; no standalone default asserted. Evidence&#58; existing&#45;chiller&#45;explicit.
  - reoptjl/models.py&#58;ExistingChillerInputs.installed&#95;cost&#95;per&#95;ton
* - ExistingChiller.max&#95;thermal&#95;factor&#95;on&#95;peak&#95;load
  - FloatField
  - unknown
  - Factor on peak thermal LOAD which the electric chiller can supply. This accounts for the assumed size of the electric chiller which typically has a safety factor above the peak load.This factor limits the max production which could otherwise be exploited with ColdThermalStorage
  - 1.25
  - maximum&#58; 5.0, minimum&#58; 0.0
  - 1.25
  - 1.25
  - reoptjl/models.py&#58;ExistingChillerInputs.max&#95;thermal&#95;factor&#95;on&#95;peak&#95;load
* - ExistingChiller.retire&#95;in&#95;optimal
  - BooleanField
  - unitless
  - Boolean indicator if the existing chiller is unavailable in the optimal case &#40;still used in BAU&#41;
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;ExistingChillerInputs.retire&#95;in&#95;optimal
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
* - ExistingChiller.cop
  - COP omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - thermal&#45;declarations&#45;omitted; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ExistingChiller.cop
  - COP supplied explicitly
  - In the worker payload for Julia
  - 3.5
  - thermal&#45;declarations&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```
