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
* - ElectricTariff.add&#95;monthly&#95;rates&#95;to&#95;urdb&#95;rate
  - BooleanField
  - unitless
  - Set to true to add the monthly blended energy rates and demand charges to the URDB rate schedule. Otherwise, blended rates will only be considered if a URDB rate is not provided.
  - false
  - Not declared
  - false
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;inline&#45;urdb&#45;with&#45;adders.
  - reoptjl/models.py&#58;ElectricTariffInputs.add&#95;monthly&#95;rates&#95;to&#95;urdb&#95;rate
* - ElectricTariff.add&#95;tou&#95;energy&#95;rates&#95;to&#95;urdb&#95;rate
  - BooleanField
  - unitless
  - Set to true to add tou&#95;energy&#95;rates&#95;per&#95;kwh to the URDB rate schedule. Otherwise, tou energy rates will only be considered if a URDB rate is not provided.
  - false
  - Not declared
  - false
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;inline&#45;urdb&#45;with&#45;adders.
  - reoptjl/models.py&#58;ElectricTariffInputs.add&#95;tou&#95;energy&#95;rates&#95;to&#95;urdb&#95;rate
* - ElectricTariff.blended&#95;annual&#95;demand&#95;rate
  - FloatField
  - unknown
  - Average monthly demand charge &#40;&#36; per kW per month&#41;. Rate will be applied to monthly peak demand.
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;annual&#45;demand&#45;and&#45;coincident&#45;peaks.
  - reoptjl/models.py&#58;ElectricTariffInputs.blended&#95;annual&#95;demand&#95;rate
* - ElectricTariff.blended&#95;annual&#95;energy&#95;rate
  - FloatField
  - unknown
  - Annual blended energy rate &#40;total annual energy in kWh divided by annual cost in &#36;&#41;
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;annual&#45;rate&#45;defaults.
  - reoptjl/models.py&#58;ElectricTariffInputs.blended&#95;annual&#95;energy&#95;rate
* - ElectricTariff.coincident&#95;peak&#95;load&#95;active&#95;time&#95;steps
  - ArrayField
  - unknown
  - The optional coincident&#95;peak&#95;load&#95;charge&#95;per&#95;kw will apply to the max grid&#45;purchased power during these time steps. Note time steps are indexed to a base of 1 not 0.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;annual&#45;demand&#45;and&#45;coincident&#45;peaks.
  - reoptjl/models.py&#58;ElectricTariffInputs.coincident&#95;peak&#95;load&#95;active&#95;time&#95;steps
* - ElectricTariff.coincident&#95;peak&#95;load&#95;charge&#95;per&#95;kw
  - ArrayField
  - unknown
  - Optional coincident peak demand charge that is applied to the max load during the time&#95;steps specified in coincident&#95;peak&#95;load&#95;active&#95;time&#95;steps
  - &#91;&#93;
  - maximum&#58; 100000000.0, minimum&#58; 0
  - No value assigned at this stage.
  - &#91;&#93;
  - reoptjl/models.py&#58;ElectricTariffInputs.coincident&#95;peak&#95;load&#95;charge&#95;per&#95;kw
* - ElectricTariff.export&#95;rate&#95;beyond&#95;net&#95;metering&#95;limit
  - ArrayField
  - unknown
  - Price of electricity sold back to the grid above the site load, regardless of net metering. Can be a scalar value, which applies for all&#45;time, or an array with time&#45;sensitive values. If an array is input then it must have a length of 8760, 17520, or 35040. The inputed array values are up/down&#45;sampled using mean values to match the Scenario time&#95;steps&#95;per&#95;hour.
  - &#91;&#93;
  - minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;monthly&#45;rate&#45;with&#45;export.
  - reoptjl/models.py&#58;ElectricTariffInputs.export&#95;rate&#95;beyond&#95;net&#95;metering&#95;limit
* - ElectricTariff.monthly&#95;demand&#95;rates
  - ArrayField
  - unknown
  - Array &#40;length of 12&#41; of blended demand charges in dollars per kW
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;monthly&#45;rate&#45;with&#45;export.
  - reoptjl/models.py&#58;ElectricTariffInputs.monthly&#95;demand&#95;rates
* - ElectricTariff.monthly&#95;energy&#95;rates
  - ArrayField
  - unknown
  - Array &#40;length of 12&#41; of blended energy rates in dollars per kWh.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;monthly&#45;rate&#45;with&#45;export.
  - reoptjl/models.py&#58;ElectricTariffInputs.monthly&#95;energy&#95;rates
* - ElectricTariff.tou&#95;energy&#95;rates&#95;per&#95;kwh
  - ArrayField
  - unknown
  - Time&#45;of&#45;use energy rates, provided by user. Must be an array with length equal to number of time steps per year. Hourly or 15 minute rates allowed.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;inline&#45;urdb&#45;with&#45;adders.
  - reoptjl/models.py&#58;ElectricTariffInputs.tou&#95;energy&#95;rates&#95;per&#95;kwh
* - ElectricTariff.urdb&#95;label
  - TextField
  - unknown
  - Label attribute of utility rate structure from Utility Rate Database API https&#58;//openei.org/services/doc/rest/util&#95;rates/?version=8
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;urdb&#45;label&#45;transport&#45;fixture.
  - reoptjl/models.py&#58;ElectricTariffInputs.urdb&#95;label
* - ElectricTariff.urdb&#95;metadata
  - JSONField
  - unknown
  - Utility rate meta data from Utility Rate Database API
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;urdb&#45;label&#45;transport&#45;fixture.
  - reoptjl/models.py&#58;ElectricTariffInputs.urdb&#95;metadata
* - ElectricTariff.urdb&#95;rate&#95;name
  - TextField
  - unknown
  - Name of utility rate from Utility Rate Database https&#58;//openei.org/wiki/Utility&#95;Rate&#95;Database
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;urdb&#45;by&#45;name&#45;transport&#45;fixture.
  - reoptjl/models.py&#58;ElectricTariffInputs.urdb&#95;rate&#95;name
* - ElectricTariff.urdb&#95;response
  - JSONField
  - unknown
  - Utility rate structure from Utility Rate Database API https&#58;//openei.org/services/doc/rest/util&#95;rates/?version=8
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;inline&#45;urdb&#45;with&#45;adders.
  - reoptjl/models.py&#58;ElectricTariffInputs.urdb&#95;response
* - ElectricTariff.urdb&#95;utility&#95;name
  - TextField
  - unknown
  - Name of Utility from Utility Rate Database https&#58;//openei.org/wiki/Utility&#95;Rate&#95;Database
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;urdb&#45;by&#45;name&#45;transport&#45;fixture.
  - reoptjl/models.py&#58;ElectricTariffInputs.urdb&#95;utility&#95;name
* - ElectricTariff.wholesale&#95;rate
  - ArrayField
  - unknown
  - Price of electricity sold back to the grid in absence of net metering. Can be a scalar value, which applies for all&#45;time, or an array with time&#45;sensitive values. If an array is input then it must have a length of 8760, 17520, or 35040. The inputed arrayvalues are up/down&#45;sampled using mean values to match the Settings.time&#95;steps&#95;per&#95;hour.
  - &#91;&#93;
  - minimum&#58; 0
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; tariff&#45;monthly&#45;rate&#45;with&#45;export.
  - reoptjl/models.py&#58;ElectricTariffInputs.wholesale&#95;rate
```

### Alternative input sets declared by the model

These are declarations, not a complete account of validation behavior.

- urdb&#95;response
- monthly&#95;demand&#95;rates, monthly&#95;energy&#95;rates
- blended&#95;annual&#95;energy&#95;rate, blended&#95;annual&#95;demand&#95;rate
- urdb&#95;label
- urdb&#95;utility&#95;name, urdb&#95;rate&#95;name
- tou&#95;energy&#95;rates&#95;per&#95;kwh

### Verified effective-value examples

These rows describe tested scenarios only. Omitted from a worker payload does not mean Julia assigns no default. A missing example is not evidence that a field has no default.

```{list-table}
:header-rows: 1

* - Field
  - Scenario
  - Stage
  - Observed result
  - Probe and source
* - ElectricTariff.wholesale&#95;rate
  - Wholesale export rate omitted
  - In the worker payload for Julia
  - Omitted at this stage
  - utility&#45;tariff&#45;defaults; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - ElectricTariff.wholesale&#95;rate
  - A single wholesale export rate supplied
  - In the worker payload for Julia
  - 0.05
  - utility&#45;tariff&#45;explicit; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```

The URDB probes verify API validation and serialization using local fixtures. They do not verify whether a label or name pair exists in the external utility rate database.
