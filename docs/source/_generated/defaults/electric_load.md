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
* - ElectricLoad.annual&#95;kwh
  - FloatField
  - unknown
  - Annual site energy consumption from electricity, in kWh, used to scale simulated default building load profile for the site's climate zone
  - Not declared
  - maximum&#58; 10000000000, minimum&#58; 1
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;load&#45;normalized&#45;annual&#45;energy.
  - reoptjl/models.py&#58;ElectricLoadInputs.annual&#95;kwh
* - ElectricLoad.blended&#95;doe&#95;reference&#95;names
  - ArrayField
  - unknown
  - Used in concert with blended&#95;doe&#95;reference&#95;percents to create a blended load profile from multiple DoE Commercial Reference Buildings.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;load&#45;blended&#45;shifts.
  - reoptjl/models.py&#58;ElectricLoadInputs.blended&#95;doe&#95;reference&#95;names
* - ElectricLoad.blended&#95;doe&#95;reference&#95;percents
  - ArrayField
  - unknown
  - Used in concert with blended&#95;doe&#95;reference&#95;names to create a blended load profile from multiple DoE Commercial Reference Buildings. Must sum to 1.0.
  - &#91;&#93;
  - maximum&#58; 1.0, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;load&#45;blended&#45;shifts.
  - reoptjl/models.py&#58;ElectricLoadInputs.blended&#95;doe&#95;reference&#95;percents
* - ElectricLoad.critical&#95;load&#95;fraction
  - FloatField
  - unknown
  - Critical load factor is multiplied by the typical load to determine the critical load that must be met during an outage. Value must be between zero and one, inclusive.
  - 0.5
  - maximum&#58; 2, minimum&#58; 0
  - Settings.off&#95;grid&#95;flag = false&#58; 0.5; Settings.off&#95;grid&#95;flag = true&#58; 1.0
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;load&#45;custom&#45;off&#45;grid, electric&#45;load&#45;normalized&#45;annual&#45;energy.
  - reoptjl/models.py&#58;ElectricLoadInputs.critical&#95;load&#95;fraction
* - ElectricLoad.critical&#95;loads&#95;kw
  - ArrayField
  - unknown
  - Critical load during an outage period. Must be hourly &#40;8,760 samples&#41;, 30 minute &#40;17,520 samples&#41;,or 15 minute &#40;35,040 samples&#41;. All non&#45;net load values must be greater than or equal to zero.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;load&#45;monthly&#45;with&#45;critical&#45;series.
  - reoptjl/models.py&#58;ElectricLoadInputs.critical&#95;loads&#95;kw
* - ElectricLoad.critical&#95;loads&#95;kw&#95;is&#95;net
  - BooleanField
  - unitless
  - If there is existing PV, must specify whether provided load is the net load after existing PV or not.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;ElectricLoadInputs.critical&#95;loads&#95;kw&#95;is&#95;net
* - ElectricLoad.doe&#95;reference&#95;name
  - TextField
  - unknown
  - Simulated load profile from DOE Commercial Reference Buildings https&#58;//energy.gov/eere/buildings/commercial&#45;reference&#45;buildings
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;load&#45;reference&#45;shift.
  - reoptjl/models.py&#58;ElectricLoadInputs.doe&#95;reference&#95;name
* - ElectricLoad.loads&#95;kw
  - ArrayField
  - unknown
  - Typical load over all hours in one year. Must be hourly &#40;8,760 samples&#41;, 30 minute &#40;17,520 samples&#41;, or 15 minute &#40;35,040 samples&#41;. All non&#45;net load values must be greater than or equal to zero.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;load&#45;custom&#45;subhourly.
  - reoptjl/models.py&#58;ElectricLoadInputs.loads&#95;kw
* - ElectricLoad.loads&#95;kw&#95;is&#95;net
  - BooleanField
  - unitless
  - If there is existing PV, must specify whether provided load is the net load after existing PV or not.
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;ElectricLoadInputs.loads&#95;kw&#95;is&#95;net
* - ElectricLoad.min&#95;load&#95;met&#95;annual&#95;fraction
  - FloatField
  - unknown
  - Only applicable when off&#95;grid&#95;flag = True. Fraction of the load that must be met on an annual energy basis.
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - Settings.off&#95;grid&#95;flag = false&#58; 1.0; Settings.off&#95;grid&#95;flag = true&#58; 0.99999
  - Calculated by REopt.ElectricLoad
  - reoptjl/models.py&#58;ElectricLoadInputs.min&#95;load&#95;met&#95;annual&#95;fraction
* - ElectricLoad.monthly&#95;peaks&#95;kw
  - ArrayField
  - unknown
  - Monthly peak power consumption &#40;an array 12 entries long&#41;, in kW, used to scale either loads&#95;kw series &#40;with normalize&#95;and&#95;scale&#95;load&#95;profile&#95;input&#41; or the simulated default building load profile for the site's climate zone.Monthly energy is maintained while scaling to the monthly peaks.
  - &#91;&#93;
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;load&#45;custom&#45;monthly&#45;peaks.
  - reoptjl/models.py&#58;ElectricLoadInputs.monthly&#95;peaks&#95;kw
* - ElectricLoad.monthly&#95;totals&#95;kwh
  - ArrayField
  - unknown
  - Monthly site energy consumption &#40;an array 12 entries long&#41;, in kWh, used to scale either loads&#95;kw series &#40;with normalize&#95;and&#95;scale&#95;load&#95;profile&#95;input&#41; or the simulated default building load profile for the site's climate zone
  - &#91;&#93;
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;load&#45;monthly&#45;with&#45;critical&#45;series.
  - reoptjl/models.py&#58;ElectricLoadInputs.monthly&#95;totals&#95;kwh
* - ElectricLoad.normalize&#95;and&#95;scale&#95;load&#95;profile&#95;input
  - BooleanField
  - unitless
  - Takes the input loads&#95;kw and normalizes and scales it to the inputs annual&#95;kwh, monthly&#95;totals&#95;kwh, and/or monthly&#95;peaks&#95;kw.
  - false
  - Not declared
  - false
  - Transformed input; no standalone default asserted. Evidence&#58; electric&#45;load&#45;normalized&#45;annual&#45;energy.
  - reoptjl/models.py&#58;ElectricLoadInputs.normalize&#95;and&#95;scale&#95;load&#95;profile&#95;input
* - ElectricLoad.operating&#95;reserve&#95;required&#95;fraction
  - FloatField
  - unknown
  - Only applicable when off&#95;grid&#95;flag=True; defaults to 0.1 &#40;10 pct&#41; for off&#45;grid scenarios and fixed at 0 otherwise.Required operating reserves applied to each timestep as a fraction of electric load in that timestep.
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - Settings.off&#95;grid&#95;flag = false&#58; 0.0; Settings.off&#95;grid&#95;flag = true&#58; 0.1
  - Calculated by REopt.ElectricLoad
  - reoptjl/models.py&#58;ElectricLoadInputs.operating&#95;reserve&#95;required&#95;fraction
* - ElectricLoad.year
  - IntegerField
  - unknown
  - Year of Custom Load Profile. If a custom load profile is uploaded via the loads&#95;kw parameter, it is important that this year correlates with the load profile so that weekdays/weekends are determined correctly for the utility rate tariff. If a DOE Reference Building profile &#40;aka 'simulated' profile&#41; is used, the year is set to 2017 since the DOE profiles start on a Sunday.
  - Not declared
  - maximum&#58; 9999, minimum&#58; 1
  - Calculated by ElectricLoadInputs.clean
  - Calculated by REopt.ElectricLoad
  - reoptjl/models.py&#58;ElectricLoadInputs.year
```

### Alternative input sets declared by the model

These are declarations, not a complete account of validation behavior.

- loads&#95;kw
- doe&#95;reference&#95;name, monthly&#95;totals&#95;kwh
- annual&#95;kwh, doe&#95;reference&#95;name
- doe&#95;reference&#95;name
- blended&#95;doe&#95;reference&#95;names, blended&#95;doe&#95;reference&#95;percents

### Verified effective-value examples

These rows describe tested scenarios only. Omitted from a worker payload does not mean Julia assigns no default. A missing example is not evidence that a field has no default.

```{list-table}
:header-rows: 1

* - Field
  - Scenario
  - Stage
  - Observed result
  - Probe and source
* - ElectricLoad.critical&#95;load&#95;fraction
  - Grid&#45;connected; fraction omitted
  - In the worker payload for Julia
  - 50.00%
  - storage&#45;load&#45;grid&#45;defaults; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricLoad.critical&#95;load&#95;fraction
  - Grid&#45;connected; 40% supplied and preserved
  - In the worker payload for Julia
  - 40.00%
  - storage&#45;load&#45;grid&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricLoad.critical&#95;load&#95;fraction
  - Off&#45;grid; 40% supplied but overridden
  - In the worker payload for Julia
  - 100.00%
  - storage&#45;load&#45;off&#45;grid&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricLoad.year
  - DOE reference profile; submitted year is 2024
  - In the worker payload for Julia
  - 2017
  - load&#45;reference&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricLoad.year
  - Direct electric load series; submitted year is 2024
  - In the worker payload for Julia
  - 2024
  - load&#45;direct&#45;time&#45;series&#45;resampled; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricLoad.year
  - Direct electric load series; year omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - load&#45;direct&#45;default&#45;year&#45;and&#45;fractions; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```
