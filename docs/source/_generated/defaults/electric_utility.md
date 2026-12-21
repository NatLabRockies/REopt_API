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
* - ElectricUtility.allow&#95;simultaneous&#95;export&#95;import
  - BooleanField
  - unitless
  - If true the site has two meters &#40;in effect&#41;.
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;ElectricUtilityInputs.allow&#95;simultaneous&#95;export&#95;import
* - ElectricUtility.avert&#95;emissions&#95;region
  - TextField
  - unknown
  - Name of the AVERT emissions region to use. Options are&#58; 'California', 'Central', 'Florida', 'Mid&#45;Atlantic', 'Midwest', 'Carolinas', 'New England', 'Northwest', 'New York', 'Rocky Mountains', 'Southeast', 'Southwest', 'Tennessee', 'Texas', 'Alaska', 'Hawaii &#40;except Oahu&#41;', 'Hawaii &#40;Oahu&#41;'. If emissions&#95;factor&#95;series&#95;lb&#95;&#60;pollutant&#62;&#95;per&#95;kwh inputs are not provided, avert&#95;emissions&#95;region overrides latitude and longitude in determining emissions factors.
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Calculated by REopt.ElectricUtility
  - reoptjl/models.py&#58;ElectricUtilityInputs.avert&#95;emissions&#95;region
* - ElectricUtility.cambium&#95;cef&#95;metric
  - TextField
  - unknown
  - Options = &#91;'cef&#95;load', 'cef&#95;gen'&#93;. cef&#95;load is the fraction of generation that is clean, for the generation that is allocated to a region’s end&#45;use load; cef&#95;gen is the fraction of generation that is clean within a region.
  - "cef&#95;load"
  - Not declared
  - "cef&#95;load"
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;cambium&#45;transport&#45;fixture.
  - reoptjl/models.py&#58;ElectricUtilityInputs.cambium&#95;cef&#95;metric
* - ElectricUtility.cambium&#95;co2&#95;metric
  - TextField
  - unknown
  - Emissions metric used. Default is Long&#45;run marginal emissions rate for CO2&#45;equivalant, combined combustion and pre&#45;combustion emissions rates. Options&#58; See metric definitions and names in the Cambium documentation.
  - "lrmer&#95;co2e"
  - Not declared
  - "lrmer&#95;co2e"
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;cambium&#45;transport&#45;fixture.
  - reoptjl/models.py&#58;ElectricUtilityInputs.cambium&#95;co2&#95;metric
* - ElectricUtility.cambium&#95;grid&#95;level
  - TextField
  - unknown
  - Impacts grid climate emissions calculation. Options&#58; &#91;'enduse' or 'busbar'&#93;. Busbar refers to point where bulk generating stations connect to grid; enduse refers to point of consumption &#40;includes distribution loss rate&#41;.
  - "enduse"
  - Not declared
  - "enduse"
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;cambium&#45;transport&#45;fixture.
  - reoptjl/models.py&#58;ElectricUtilityInputs.cambium&#95;grid&#95;level
* - ElectricUtility.cambium&#95;levelization&#95;years
  - IntegerField
  - unknown
  - Expected lifetime or analysis period of the intervention being studied. Emissions and clean energy fraction will be averaged over this period. Default&#58; analysis&#95;years &#40;from Financial struct&#41;
  - Not declared
  - maximum&#58; 100, minimum&#58; 1
  - Calculated by InputValidator.cross&#95;clean
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;cambium&#45;transport&#45;fixture.
  - reoptjl/models.py&#58;ElectricUtilityInputs.cambium&#95;levelization&#95;years
* - ElectricUtility.cambium&#95;location&#95;type
  - TextField
  - unknown
  - Geographic boundary at which emissions and clean energy fraction are calculated. Options&#58; &#91;'Nations', 'GEA Regions 2023'&#93;.
  - "GEA Regions 2023"
  - Not declared
  - "GEA Regions 2023"
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;cambium&#45;transport&#45;fixture.
  - reoptjl/models.py&#58;ElectricUtilityInputs.cambium&#95;location&#95;type
* - ElectricUtility.cambium&#95;scenario
  - TextField
  - unknown
  - Cambium Scenario for evolution of electricity sector &#40;see Cambium documentation for descriptions&#41;.Options&#58; &#91;'Mid&#45;case', 'Low renewable energy cost', 'High renewable energy cost', 'High demand growth', 'Low natural gas prices', 'High natural gas prices', 'Mid&#45;case with 95% decarbonization by 2050', 'Mid&#45;case with 100% decarbonization by 2035'&#93;
  - "Mid&#45;case"
  - Not declared
  - "Mid&#45;case"
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;cambium&#45;transport&#45;fixture.
  - reoptjl/models.py&#58;ElectricUtilityInputs.cambium&#95;scenario
* - ElectricUtility.cambium&#95;start&#95;year
  - IntegerField
  - unknown
  - First year of operation of system. Emissions will be levelized starting in this year for the duration of cambium&#95;levelization&#95;years.
  - 2025
  - maximum&#58; 2050, minimum&#58; 2025
  - 2025
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;cambium&#45;transport&#45;fixture.
  - reoptjl/models.py&#58;ElectricUtilityInputs.cambium&#95;start&#95;year
* - ElectricUtility.co2&#95;from&#95;avert
  - BooleanField
  - unitless
  - Default is to use Cambium data for CO2 grid emissions. Set to &#96;true&#96; to instead use data from the EPA's AVERT database.
  - false
  - Not declared
  - false
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;avert&#45;co2&#45;packaged&#45;alaska.
  - reoptjl/models.py&#58;ElectricUtilityInputs.co2&#95;from&#95;avert
* - ElectricUtility.emissions&#95;factor&#95;CO2&#95;decrease&#95;fraction
  - FloatField
  - unknown
  - Not applied with use of Cambium data for climate emissions. Annual percent decrease in the total annual CO2 emissions rate of the grid. A negative value indicates an annual increase.
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - Calculated by ElectricUtilityInputs.clean
  - Calculated by REopt.ElectricUtility
  - reoptjl/models.py&#58;ElectricUtilityInputs.emissions&#95;factor&#95;CO2&#95;decrease&#95;fraction
* - ElectricUtility.emissions&#95;factor&#95;NOx&#95;decrease&#95;fraction
  - FloatField
  - unknown
  - Annual percent decrease in the total annual NOx marginal emissions rate of the grid. A negative value indicates an annual increase.
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - 0.0459
  - 0.0459
  - reoptjl/models.py&#58;ElectricUtilityInputs.emissions&#95;factor&#95;NOx&#95;decrease&#95;fraction
* - ElectricUtility.emissions&#95;factor&#95;PM25&#95;decrease&#95;fraction
  - FloatField
  - unknown
  - Annual percent decrease in the total annual PM2.5 marginal emissions rate of the grid. A negative value indicates an annual increase.
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - 0.0459
  - 0.0459
  - reoptjl/models.py&#58;ElectricUtilityInputs.emissions&#95;factor&#95;PM25&#95;decrease&#95;fraction
* - ElectricUtility.emissions&#95;factor&#95;SO2&#95;decrease&#95;fraction
  - FloatField
  - unknown
  - Annual percent decrease in the total annual SO2 marginal emissions rate of the grid. A negative value indicates an annual increase.
  - Not declared
  - maximum&#58; 1, minimum&#58; &#45;1
  - 0.0459
  - 0.0459
  - reoptjl/models.py&#58;ElectricUtilityInputs.emissions&#95;factor&#95;SO2&#95;decrease&#95;fraction
* - ElectricUtility.emissions&#95;factor&#95;series&#95;lb&#95;CO2&#95;per&#95;kwh
  - ArrayField
  - unknown
  - CO2 emissions factor over all hours in one year. Can be provided as either a single constant fraction that will be applied across all timesteps, or an annual timeseries array at an hourly &#40;8,760 samples&#41;, 30 minute &#40;17,520 samples&#41;, or 15 minute &#40;35,040 samples&#41; resolution.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;custom&#45;grid&#45;defaults.
  - reoptjl/models.py&#58;ElectricUtilityInputs.emissions&#95;factor&#95;series&#95;lb&#95;CO2&#95;per&#95;kwh
* - ElectricUtility.emissions&#95;factor&#95;series&#95;lb&#95;NOx&#95;per&#95;kwh
  - ArrayField
  - unknown
  - NOx emissions factor over all hours in one year. Can be provided as either a single constant fraction that will be applied across all timesteps, or an annual timeseries array at an hourly &#40;8,760 samples&#41;, 30 minute &#40;17,520 samples&#41;, or 15 minute &#40;35,040 samples&#41; resolution.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;custom&#45;grid&#45;defaults.
  - reoptjl/models.py&#58;ElectricUtilityInputs.emissions&#95;factor&#95;series&#95;lb&#95;NOx&#95;per&#95;kwh
* - ElectricUtility.emissions&#95;factor&#95;series&#95;lb&#95;PM25&#95;per&#95;kwh
  - ArrayField
  - unknown
  - PM2.5 emissions factor over all hours in one year. Can be provided as either a single constant fraction that will be applied across all timesteps, or an annual timeseries array at an hourly &#40;8,760 samples&#41;, 30 minute &#40;17,520 samples&#41;, or 15 minute &#40;35,040 samples&#41; resolution.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;custom&#45;grid&#45;defaults.
  - reoptjl/models.py&#58;ElectricUtilityInputs.emissions&#95;factor&#95;series&#95;lb&#95;PM25&#95;per&#95;kwh
* - ElectricUtility.emissions&#95;factor&#95;series&#95;lb&#95;SO2&#95;per&#95;kwh
  - ArrayField
  - unknown
  - SO2 emissions factor over all hours in one year. Can be provided as either a single constant fraction that will be applied across all timesteps, or an annual timeseries array at an hourly &#40;8,760 samples&#41;, 30 minute &#40;17,520 samples&#41;, or 15 minute &#40;35,040 samples&#41; resolution.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;custom&#45;grid&#45;defaults.
  - reoptjl/models.py&#58;ElectricUtilityInputs.emissions&#95;factor&#95;series&#95;lb&#95;SO2&#95;per&#95;kwh
* - ElectricUtility.interconnection&#95;limit&#95;kw
  - FloatField
  - unknown
  - Limit on total system capacity that can be interconnected to the grid.
  - 1000000000.0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 1000000000.0
  - 1000000000.0
  - reoptjl/models.py&#58;ElectricUtilityInputs.interconnection&#95;limit&#95;kw
* - ElectricUtility.net&#95;metering&#95;limit&#95;kw
  - FloatField
  - unknown
  - Upper limit on the total capacity of technologies that can participate in net metering agreement.
  - 0
  - maximum&#58; 1000000000.0, minimum&#58; 0
  - 0
  - 0
  - reoptjl/models.py&#58;ElectricUtilityInputs.net&#95;metering&#95;limit&#95;kw
* - ElectricUtility.outage&#95;durations
  - ArrayField
  - unknown
  - One&#45;to&#45;one with outage&#95;probabilities. A list of possible time step durations of the grid outage. This input is used for robust optimization across multiple outages. The maximum &#40;over outage&#95;start&#95;time&#95;steps&#41; of the expected value &#40;over outage&#95;durations with probabilities outage&#95;probabilities&#41; of outage cost is included in the objective function minimized by REopt.
  - &#91;&#93;
  - maximum&#58; 2147483647, minimum&#58; 1
  - No value assigned at this stage.
  - &#91;&#93;
  - reoptjl/models.py&#58;ElectricUtilityInputs.outage&#95;durations
* - ElectricUtility.outage&#95;end&#95;time&#95;step
  - IntegerField
  - unknown
  - Time step that grid outage ends. Must be greater than or equal to outage&#95;start&#95;time&#95;step. Use to model a single, deterministic outage.
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; 1
  - No value assigned at this stage.
  - 0
  - reoptjl/models.py&#58;ElectricUtilityInputs.outage&#95;end&#95;time&#95;step
* - ElectricUtility.outage&#95;probabilities
  - ArrayField
  - unknown
  - One&#45;to&#45;one with outage&#95;durations. The probability of each duration of the grid outage. Defaults to equal probability for each duration. This input is used for robust optimization across multiple outages. The maximum &#40;over outage&#95;start&#95;time&#95;steps&#41; of the expected value &#40;over outage&#95;durations with probabilities outage&#95;probabilities&#41; of outage cost is included in the objective function minimized by REopt.
  - &#91;&#93;
  - maximum&#58; 1, minimum&#58; 0
  - Calculated by ElectricUtilityInputs.clean
  - Calculated by REopt.ElectricUtility
  - reoptjl/models.py&#58;ElectricUtilityInputs.outage&#95;probabilities
* - ElectricUtility.outage&#95;start&#95;time&#95;step
  - IntegerField
  - unknown
  - Time step that grid outage starts. Must be less than or equal to outage&#95;end&#95;time&#95;step. Use to model a single, deterministic outage.
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; 1
  - No value assigned at this stage.
  - 0
  - reoptjl/models.py&#58;ElectricUtilityInputs.outage&#95;start&#95;time&#95;step
* - ElectricUtility.outage&#95;start&#95;time&#95;steps
  - ArrayField
  - unknown
  - A list of time steps that the grid outage may start. This input is used for robust optimization across multiple outages. The maximum &#40;over outage&#95;start&#95;time&#95;steps&#41; of the expected value &#40;over outage&#95;durations with probabilities outage&#95;probabilities&#41; of outage cost is included in the objective function minimized by REopt.
  - &#91;&#93;
  - maximum&#58; 2147483647, minimum&#58; 1
  - No value assigned at this stage.
  - &#91;&#93;
  - reoptjl/models.py&#58;ElectricUtilityInputs.outage&#95;start&#95;time&#95;steps
* - ElectricUtility.renewable&#95;energy&#95;fraction&#95;series
  - ArrayField
  - unknown
  - Fraction of energy supplied by the grid that is renewable. Can be scalar or timeseries &#40;aligned with time&#95;steps&#95;per&#95;hour&#41;.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; utility&#45;custom&#45;grid&#45;defaults.
  - reoptjl/models.py&#58;ElectricUtilityInputs.renewable&#95;energy&#95;fraction&#95;series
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
* - ElectricUtility.cambium&#95;levelization&#95;years
  - No outage starts; levelization period omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - utility&#45;tariff&#45;defaults; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricUtility.cambium&#95;levelization&#95;years
  - Outage starts and a 30&#45;year analysis; levelization period omitted
  - In the worker payload for Julia
  - 30
  - utility&#45;outage&#45;uniform; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricUtility.outage&#95;probabilities
  - Two outage durations; probabilities omitted
  - In the worker payload for Julia
  - &#91;0.5, 0.5&#93;
  - utility&#45;outage&#45;uniform; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricUtility.outage&#95;probabilities
  - Two outage durations; probabilities supplied explicitly
  - In the worker payload for Julia
  - &#91;0.2, 0.8&#93;
  - utility&#45;outage&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```
