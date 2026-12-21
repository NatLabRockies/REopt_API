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
* - ProcessHeatLoad.addressable&#95;load&#95;fraction
  - ArrayField
  - unknown
  - Fraction of input fuel load which is addressable by heating technologies &#40;default is 1.0&#41;.Can be a scalar or vector with length aligned with use of monthly&#95;mmbtu &#40;12&#41; or fuel&#95;loads&#95;mmbtu&#95;per&#95;hour.
  - &#91;&#93;
  - maximum&#58; 1.0, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; process&#45;heating&#45;load&#45;addressable&#45;series.
  - reoptjl/models.py&#58;ProcessHeatLoadInputs.addressable&#95;load&#95;fraction
* - ProcessHeatLoad.annual&#95;mmbtu
  - FloatField
  - unknown
  - Annual site process heat fuel consumption, used to scale simulated default industry load profile &#91;MMBtu&#93;
  - Not declared
  - maximum&#58; 100000000.0, minimum&#58; 0.0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; process&#45;heating&#45;load&#45;reference&#45;annual.
  - reoptjl/models.py&#58;ProcessHeatLoadInputs.annual&#95;mmbtu
* - ProcessHeatLoad.blended&#95;industrial&#95;reference&#95;names
  - ArrayField
  - unknown
  - Used in concert with blended&#95;industrial&#95;reference&#95;percents to create a blended load profile from multiple Industrial reference facility/sector types.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; process&#45;heating&#45;load&#45;blended&#45;shifts.
  - reoptjl/models.py&#58;ProcessHeatLoadInputs.blended&#95;industrial&#95;reference&#95;names
* - ProcessHeatLoad.blended&#95;industrial&#95;reference&#95;percents
  - ArrayField
  - unknown
  - Used in concert with blended&#95;industrial&#95;reference&#95;names to create a blended load profile from multiple Industrial reference facility/sector types. Must sum to 1.0.
  - &#91;&#93;
  - maximum&#58; 1.0, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; process&#45;heating&#45;load&#45;blended&#45;shifts.
  - reoptjl/models.py&#58;ProcessHeatLoadInputs.blended&#95;industrial&#95;reference&#95;percents
* - ProcessHeatLoad.fuel&#95;loads&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Vector of process heat fuel loads &#91;mmbtu/hr&#93; over one year. Must be hourly &#40;8,760 samples&#41;, 30 minute &#40;17,520 samples&#41;, or 15 minute &#40;35,040 samples&#41;. All non&#45;net load values must be greater than or equal to zero.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; process&#45;heating&#45;load&#45;addressable&#45;series.
  - reoptjl/models.py&#58;ProcessHeatLoadInputs.fuel&#95;loads&#95;mmbtu&#95;per&#95;hour
* - ProcessHeatLoad.industrial&#95;reference&#95;name
  - TextField
  - unknown
  - Industrial process heat load reference facility/sector type
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; process&#45;heating&#45;load&#45;reference&#45;annual.
  - reoptjl/models.py&#58;ProcessHeatLoadInputs.industrial&#95;reference&#95;name
* - ProcessHeatLoad.monthly&#95;mmbtu
  - ArrayField
  - unknown
  - Monthly site process heat fuel consumption in &#91;MMbtu&#93;, used to scale simulated default building load profile for the site's climate zone
  - &#91;&#93;
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; process&#45;heating&#45;load&#45;monthly&#45;calendar.
  - reoptjl/models.py&#58;ProcessHeatLoadInputs.monthly&#95;mmbtu
* - ProcessHeatLoad.normalize&#95;and&#95;scale&#95;load&#95;profile&#95;input
  - BooleanField
  - unitless
  - Takes the input fuel&#95;loads&#95;mmbtu&#95;per&#95;hour and normalizes and scales it to annual or monthly energy inputs.
  - false
  - Not declared
  - false
  - Transformed input; no standalone default asserted. Evidence&#58; process&#45;heating&#45;load&#45;normalized.
  - reoptjl/models.py&#58;ProcessHeatLoadInputs.normalize&#95;and&#95;scale&#95;load&#95;profile&#95;input
* - ProcessHeatLoad.year
  - IntegerField
  - unknown
  - Year of Custom Load Profile. If a custom load profile is uploaded via the fuel&#95;loads&#95;mmbtu&#95;per&#95;hour parameter, it is important that this year correlates with the electric load profile so that weekdays/weekends are determined correctly for the utility rate tariff. If a Industrial Reference Building profile &#40;aka 'simulated' profile&#41; is used, the year is set to 2017 to be consistent with the DOE reference building year which starts on a Sunday.
  - Not declared
  - maximum&#58; 9999, minimum&#58; 1
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; process&#45;heating&#45;load&#45;monthly&#45;calendar.
  - reoptjl/models.py&#58;ProcessHeatLoadInputs.year
```

### Alternative input sets declared by the model

These are declarations, not a complete account of validation behavior.

- fuel&#95;loads&#95;mmbtu&#95;per&#95;hour
- industrial&#95;reference&#95;name, monthly&#95;mmbtu
- annual&#95;mmbtu, industrial&#95;reference&#95;name
- industrial&#95;reference&#95;name
- blended&#95;industrial&#95;reference&#95;names, blended&#95;industrial&#95;reference&#95;percents
- Empty alternative &#40;as declared&#41;
