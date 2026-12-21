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
* - SpaceHeatingLoad.addressable&#95;load&#95;fraction
  - ArrayField
  - unknown
  - Fraction of input fuel load which is addressable by heating technologies &#40;default is 1.0&#41;.Can be a scalar or vector with length aligned with use of monthly&#95;mmbtu &#40;12&#41; or fuel&#95;loads&#95;mmbtu&#95;per&#95;hour.
  - &#91;&#93;
  - maximum&#58; 1.0, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; space&#45;heating&#45;load&#45;normalized.
  - reoptjl/models.py&#58;SpaceHeatingLoadInputs.addressable&#95;load&#95;fraction
* - SpaceHeatingLoad.annual&#95;mmbtu
  - FloatField
  - unknown
  - Annual site space heating consumption, used to scale simulated default building load profile for the site's climate zone &#91;MMBtu&#93;
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; space&#45;heating&#45;load&#45;reference&#45;shift.
  - reoptjl/models.py&#58;SpaceHeatingLoadInputs.annual&#95;mmbtu
* - SpaceHeatingLoad.blended&#95;doe&#95;reference&#95;names
  - ArrayField
  - unknown
  - Used in concert with blended&#95;doe&#95;reference&#95;percents to create a blended load profile from multiple DoE Commercial Reference Buildings.
  - &#91;&#93;
  - Not declared
  - Calculated by InputValidator.cross&#95;clean
  - Transformed input; no standalone default asserted. Evidence&#58; space&#45;heating&#45;load&#45;blended&#45;shifts.
  - reoptjl/models.py&#58;SpaceHeatingLoadInputs.blended&#95;doe&#95;reference&#95;names
* - SpaceHeatingLoad.blended&#95;doe&#95;reference&#95;percents
  - ArrayField
  - unknown
  - Used in concert with blended&#95;doe&#95;reference&#95;names to create a blended load profile from multiple DoE Commercial Reference Buildings. Must sum to 1.0.
  - &#91;&#93;
  - maximum&#58; 1.0, minimum&#58; 0
  - Calculated by InputValidator.cross&#95;clean
  - Transformed input; no standalone default asserted. Evidence&#58; space&#45;heating&#45;load&#45;blended&#45;shifts.
  - reoptjl/models.py&#58;SpaceHeatingLoadInputs.blended&#95;doe&#95;reference&#95;percents
* - SpaceHeatingLoad.doe&#95;reference&#95;name
  - TextField
  - unknown
  - Simulated load profile from DOE Commercial Reference Buildings https&#58;//energy.gov/eere/buildings/commercial&#45;reference&#45;buildings
  - Not declared
  - Not declared
  - Calculated by InputValidator.cross&#95;clean
  - Transformed input; no standalone default asserted. Evidence&#58; space&#45;heating&#45;load&#45;reference&#45;shift.
  - reoptjl/models.py&#58;SpaceHeatingLoadInputs.doe&#95;reference&#95;name
* - SpaceHeatingLoad.fuel&#95;loads&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Vector of space heating fuel loads &#91;mmbtu/hr&#93; over one year. Must be hourly &#40;8,760 samples&#41;, 30 minute &#40;17,520 samples&#41;, or 15 minute &#40;35,040 samples&#41;. All non&#45;net load values must be greater than or equal to zero.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; space&#45;heating&#45;load&#45;subhourly.
  - reoptjl/models.py&#58;SpaceHeatingLoadInputs.fuel&#95;loads&#95;mmbtu&#95;per&#95;hour
* - SpaceHeatingLoad.monthly&#95;mmbtu
  - ArrayField
  - unknown
  - Monthly site space heating energy consumption in &#91;MMbtu&#93;, used to scale simulated default building load profile for the site's climate zone
  - &#91;&#93;
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; space&#45;heating&#45;load&#45;monthly&#45;calendar.
  - reoptjl/models.py&#58;SpaceHeatingLoadInputs.monthly&#95;mmbtu
* - SpaceHeatingLoad.normalize&#95;and&#95;scale&#95;load&#95;profile&#95;input
  - BooleanField
  - unitless
  - Takes the input fuel&#95;loads&#95;mmbtu&#95;per&#95;hour and normalizes and scales it to annual or monthly energy inputs.
  - false
  - Not declared
  - false
  - Transformed input; no standalone default asserted. Evidence&#58; space&#45;heating&#45;load&#45;normalized.
  - reoptjl/models.py&#58;SpaceHeatingLoadInputs.normalize&#95;and&#95;scale&#95;load&#95;profile&#95;input
* - SpaceHeatingLoad.year
  - IntegerField
  - unknown
  - Year of Custom Load Profile. If a custom load profile is uploaded via the fuel&#95;loads&#95;mmbtu&#95;per&#95;hour parameter, it is important that this year correlates with the electric load profile so that weekdays/weekends are determined correctly for the utility rate tariff. If a DOE Reference Building profile &#40;aka 'simulated' profile&#41; is used, the year is set to 2017 since the DOE profiles start on a Sunday.
  - Not declared
  - maximum&#58; 9999, minimum&#58; 1
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; space&#45;heating&#45;load&#45;monthly&#45;calendar.
  - reoptjl/models.py&#58;SpaceHeatingLoadInputs.year
```

### Alternative input sets declared by the model

These are declarations, not a complete account of validation behavior.

- fuel&#95;loads&#95;mmbtu&#95;per&#95;hour
- doe&#95;reference&#95;name, monthly&#95;mmbtu
- annual&#95;mmbtu, doe&#95;reference&#95;name
- doe&#95;reference&#95;name
- blended&#95;doe&#95;reference&#95;names, blended&#95;doe&#95;reference&#95;percents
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
* - SpaceHeatingLoad.addressable&#95;load&#95;fraction
  - Direct fuel load series; fraction omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - load&#45;direct&#45;default&#45;year&#45;and&#45;fractions; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - SpaceHeatingLoad.addressable&#95;load&#95;fraction
  - Direct fuel load series; fraction supplied as a scalar
  - In the worker payload for Julia
  - &#91;0.8&#93;
  - load&#45;direct&#45;time&#45;series&#45;resampled; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - SpaceHeatingLoad.blended&#95;doe&#95;reference&#95;names
  - No local profile; ElectricLoad uses a blended reference
  - In the worker payload for Julia
  - &#91;"Hospital", "LargeHotel"&#93;
  - load&#45;thermal&#45;inherits&#45;electric&#45;blend; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - SpaceHeatingLoad.blended&#95;doe&#95;reference&#95;names
  - Direct heating fuel&#45;load series
  - In the worker payload for Julia
  - Omitted at this stage
  - load&#45;direct&#45;time&#45;series&#45;resampled; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```
