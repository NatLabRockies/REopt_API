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
* - CoolingLoad.annual&#95;fraction&#95;of&#95;electric&#95;load
  - FloatField
  - unknown
  - Annual electric chiller energy consumption scalar as a fraction of total electric load applied to every time stepused to scale simulated default electric chiller load profile for the site's climate zone
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; cooling&#45;load&#45;electric&#45;fraction.
  - reoptjl/models.py&#58;CoolingLoadInputs.annual&#95;fraction&#95;of&#95;electric&#95;load
* - CoolingLoad.annual&#95;tonhour
  - FloatField
  - unknown
  - Annual electric chiller thermal energy production, in &#91;Ton&#45;Hour&#93;,used to scale simulated default electric chiller load profile for the site's climate zone
  - Not declared
  - maximum&#58; 1000000000.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; cooling&#45;load&#45;reference&#45;annual&#45;tonhours.
  - reoptjl/models.py&#58;CoolingLoadInputs.annual&#95;tonhour
* - CoolingLoad.blended&#95;doe&#95;reference&#95;names
  - ArrayField
  - unknown
  - Used in concert with blended&#95;doe&#95;reference&#95;percents to create a blended load profile from multiple DoE Commercial Reference Buildings.
  - &#91;&#93;
  - Not declared
  - Calculated by InputValidator.cross&#95;clean
  - Transformed input; no standalone default asserted. Evidence&#58; cooling&#45;load&#45;blended&#45;shifts.
  - reoptjl/models.py&#58;CoolingLoadInputs.blended&#95;doe&#95;reference&#95;names
* - CoolingLoad.blended&#95;doe&#95;reference&#95;percents
  - ArrayField
  - unknown
  - Used in concert with blended&#95;doe&#95;reference&#95;names to create a blended load profile from multiple DoE Commercial Reference Buildings to simulate buildings/campuses. Must sum to 1.0.
  - &#91;&#93;
  - maximum&#58; 1.0, minimum&#58; 0
  - Calculated by InputValidator.cross&#95;clean
  - Transformed input; no standalone default asserted. Evidence&#58; cooling&#45;load&#45;blended&#45;shifts.
  - reoptjl/models.py&#58;CoolingLoadInputs.blended&#95;doe&#95;reference&#95;percents
* - CoolingLoad.doe&#95;reference&#95;name
  - TextField
  - unknown
  - Building type to use in selecting a simulated load profile from DOE &#60;a href='https&#58; //energy.gov/eere/buildings/commercial&#45;reference&#45;buildings' target='blank'&#62;Commercial Reference Buildings&#60;/a&#62;.By default, the doe&#95;reference&#95;name of the ElectricLoad is used.
  - Not declared
  - Not declared
  - Calculated by InputValidator.cross&#95;clean
  - Transformed input; no standalone default asserted. Evidence&#58; cooling&#45;load&#45;reference&#45;annual&#45;tonhours.
  - reoptjl/models.py&#58;CoolingLoadInputs.doe&#95;reference&#95;name
* - CoolingLoad.monthly&#95;fractions&#95;of&#95;electric&#95;load
  - ArrayField
  - unknown
  - Monthly fraction of site's total electric consumption used up by electric chiller, applied to every hour of each month,to scale simulated default building load profile for the site's climate zone
  - &#91;&#93;
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; cooling&#45;load&#45;monthly&#45;fraction.
  - reoptjl/models.py&#58;CoolingLoadInputs.monthly&#95;fractions&#95;of&#95;electric&#95;load
* - CoolingLoad.monthly&#95;tonhour
  - ArrayField
  - unknown
  - Monthly site space cooling requirement in &#91;Ton&#45;Hour&#93;, used to scale simulated default building load profile for the site's climate zone
  - &#91;&#93;
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; cooling&#45;load&#45;monthly&#45;calendar.
  - reoptjl/models.py&#58;CoolingLoadInputs.monthly&#95;tonhour
* - CoolingLoad.per&#95;time&#95;step&#95;fractions&#95;of&#95;electric&#95;load
  - ArrayField
  - unknown
  - Per timestep fraction of site's total electric consumption used up by electric chiller.Must be hourly &#40;8,760 samples&#41;, 30 minute &#40;17,520 samples&#41;, or 15 minute &#40;35,040 samples&#41;.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; cooling&#45;load&#45;time&#45;step&#45;fractions.
  - reoptjl/models.py&#58;CoolingLoadInputs.per&#95;time&#95;step&#95;fractions&#95;of&#95;electric&#95;load
* - CoolingLoad.thermal&#95;loads&#95;ton
  - ArrayField
  - unknown
  - Typical electric chiller thermal production to serve the load for all hours in one year. Must be hourly &#40;8,760 samples&#41;, 30 minute &#40;17,520 samples&#41;, or 15 minute &#40;35,040 samples&#41;.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; cooling&#45;load&#45;direct&#45;tons.
  - reoptjl/models.py&#58;CoolingLoadInputs.thermal&#95;loads&#95;ton
* - CoolingLoad.year
  - IntegerField
  - unknown
  - Year of Custom Load Profile. If a custom load profile is uploaded via the thermal&#95;loads&#95;ton parameter, it is important that this year correlates with the electric load profile so that weekdays/weekends are determined correctly for the utility rate tariff. If a DOE Reference Building profile &#40;aka 'simulated' profile&#41; is used, the year is set to 2017 since the DOE profiles start on a Sunday.
  - Not declared
  - maximum&#58; 9999, minimum&#58; 1
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; cooling&#45;load&#45;monthly&#45;calendar.
  - reoptjl/models.py&#58;CoolingLoadInputs.year
```

### Alternative input sets declared by the model

These are declarations, not a complete account of validation behavior.

- thermal&#95;loads&#95;ton
- doe&#95;reference&#95;name
- blended&#95;doe&#95;reference&#95;names, blended&#95;doe&#95;reference&#95;percents
- annual&#95;fraction&#95;of&#95;electric&#95;load
- monthly&#95;fractions&#95;of&#95;electric&#95;load
- per&#95;time&#95;step&#95;fractions&#95;of&#95;electric&#95;load
- Empty alternative &#40;as declared&#41;

### Verified effective-value examples

These rows describe tested scenarios only. Omitted from a worker payload does not mean Julia assigns no default. A missing example is not evidence that a field has no default.

```{list-table}
:header-rows: 1

* - Field
  - Scenario
  - Stage
  - Observed result
  - Probe and source
* - CoolingLoad.doe&#95;reference&#95;name
  - No local profile; ElectricLoad uses the Hospital reference
  - In the worker payload for Julia
  - "Hospital"
  - load&#45;cooling&#45;inherits&#45;electric&#45;reference; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CoolingLoad.doe&#95;reference&#95;name
  - Cooling supplied as an annual electric&#45;load fraction
  - In the worker payload for Julia
  - Omitted at this stage
  - load&#45;cooling&#45;annual&#45;fraction&#45;without&#45;reference; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - CoolingLoad.doe&#95;reference&#95;name
  - Local reference profile supplied explicitly
  - In the worker payload for Julia
  - "LargeHotel"
  - load&#45;reference&#45;scaling; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```
