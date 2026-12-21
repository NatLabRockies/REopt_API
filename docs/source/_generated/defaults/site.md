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
* - Site.CO2&#95;emissions&#95;reduction&#95;max&#95;fraction
  - FloatField
  - unknown
  - Maximum allowed percentage reduction of CO2 emissions, relative to the business&#45;as&#45;usual case, over the financial lifecycle of the project.
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;SiteInputs.CO2&#95;emissions&#95;reduction&#95;max&#95;fraction
* - Site.CO2&#95;emissions&#95;reduction&#95;min&#95;fraction
  - FloatField
  - unknown
  - Minimum allowed percentage reduction of CO2 emissions, relative to the business&#45;as&#45;usual case, over the financial lifecycle of the project.
  - Not declared
  - maximum&#58; 1, minimum&#58; 0
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;SiteInputs.CO2&#95;emissions&#95;reduction&#95;min&#95;fraction
* - Site.federal&#95;procurement&#95;type
  - TextField
  - unknown
  - The capital procurement type if the site's sector is 'federal'. Options&#58; &#91;'fedowned&#95;dirpurch', 'fedowned&#95;thirdparty', 'privateowned&#95;thirdparty'&#93;
  - ""
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; site&#45;explicit.
  - reoptjl/models.py&#58;SiteInputs.federal&#95;procurement&#95;type
* - Site.federal&#95;sector&#95;state
  - TextField
  - unknown
  - The state where the site is located, if the site's sector is 'federal'. State can be written out or abbreviated.
  - ""
  - Not declared
  - No value assigned at this stage.
  - Transformed input; no standalone default asserted. Evidence&#58; site&#45;explicit.
  - reoptjl/models.py&#58;SiteInputs.federal&#95;sector&#95;state
* - Site.include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total
  - BooleanField
  - unitless
  - If True, then energy exported to the grid is included in emissions calculations.
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;SiteInputs.include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total
* - Site.include&#95;exported&#95;renewable&#95;electricity&#95;in&#95;total
  - BooleanField
  - unitless
  - If True, then renewable energy exported to the grid is counted in renewable electricity percent calculation.
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;SiteInputs.include&#95;exported&#95;renewable&#95;electricity&#95;in&#95;total
* - Site.include&#95;grid&#95;renewable&#95;fraction&#95;in&#95;RE&#95;constraints
  - BooleanField
  - unitless
  - If True, then the renewable energy content of energy from the grid is included in any min or max renewable energy requirements.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;SiteInputs.include&#95;grid&#95;renewable&#95;fraction&#95;in&#95;RE&#95;constraints
* - Site.land&#95;acres
  - FloatField
  - unknown
  - Land area in acres available for PV panel siting
  - Not declared
  - maximum&#58; 1000000, minimum&#58; 0
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;SiteInputs.land&#95;acres
* - Site.latitude
  - FloatField
  - unknown
  - The latitude of the site in decimal degrees.
  - Required in field metadata
  - maximum&#58; 90, minimum&#58; &#45;90
  - Required in the applicable context.
  - Transformed input; no standalone default asserted. Evidence&#58; site&#45;explicit.
  - reoptjl/models.py&#58;SiteInputs.latitude
* - Site.longitude
  - FloatField
  - unknown
  - The longitude of the site in decimal degrees.
  - Required in field metadata
  - maximum&#58; 180, minimum&#58; &#45;180
  - Required in the applicable context.
  - Transformed input; no standalone default asserted. Evidence&#58; site&#45;explicit.
  - reoptjl/models.py&#58;SiteInputs.longitude
* - Site.min&#95;resil&#95;time&#95;steps
  - IntegerField
  - unknown
  - The minimum number consecutive timesteps that load must be fully met once an outage begins. Only applies to multiple outage modeling using inputs outage&#95;start&#95;time&#95;steps and outage&#95;durations.If no value is provided, will default to max&#40;&#91;ElectricUtility&#93;.outage&#95;durations&#41;.
  - Not declared
  - maximum&#58; 2147483647, minimum&#58; 0
  - Calculated by InputValidator.cross&#95;clean
  - 0
  - reoptjl/models.py&#58;SiteInputs.min&#95;resil&#95;time&#95;steps
* - Site.outdoor&#95;air&#95;temperature&#95;degF
  - ArrayField
  - unknown
  - The outdoor air &#40;dry&#45;bulb&#41; temperature in degrees Fahrenheit as determined by the site's location TMY3 data from the PVWatts call or user input. This is used for GHP COP and ASHP COP and CF values based on the default or custom mapping of those.
  - &#91;&#93;
  - Not declared
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;SiteInputs.outdoor&#95;air&#95;temperature&#95;degF
* - Site.renewable&#95;electricity&#95;max&#95;fraction
  - FloatField
  - unknown
  - Maximum allowed percentage of site electric consumption met by renewable energy on an annual basis.
  - Not declared
  - maximum&#58; 10, minimum&#58; 0
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;SiteInputs.renewable&#95;electricity&#95;max&#95;fraction
* - Site.renewable&#95;electricity&#95;min&#95;fraction
  - FloatField
  - unknown
  - Minimum allowed percentage of site electric consumption met by renewable energy on an annual basis.
  - Not declared
  - maximum&#58; 10, minimum&#58; 0
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;SiteInputs.renewable&#95;electricity&#95;min&#95;fraction
* - Site.roof&#95;squarefeet
  - FloatField
  - unknown
  - Area of roof in square feet available for PV siting
  - Not declared
  - maximum&#58; 1000000000, minimum&#58; 0
  - No value assigned at this stage.
  - null
  - reoptjl/models.py&#58;SiteInputs.roof&#95;squarefeet
* - Site.sector
  - TextField
  - unknown
  - The sector of the site. Options&#58; &#91;'federal', 'commercial/industrial'&#93;
  - "commercial/industrial"
  - Not declared
  - "commercial/industrial"
  - "commercial/industrial"
  - reoptjl/models.py&#58;SiteInputs.sector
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
* - Site.min&#95;resil&#95;time&#95;steps
  - Outage durations of 8 and 24 timesteps; minimum omitted
  - In the worker payload for Julia
  - 24
  - site&#45;resilience&#45;from&#45;utility; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Site.min&#95;resil&#95;time&#95;steps
  - Outage durations of 8 and 24 timesteps; minimum explicitly set to zero
  - In the worker payload for Julia
  - 24
  - site&#45;resilience&#45;explicit&#45;zero; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Site.min&#95;resil&#95;time&#95;steps
  - Nonzero minimum supplied explicitly
  - In the worker payload for Julia
  - 4
  - site&#45;resilience&#45;supplied; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```

For a federal site, the API requires both `federal_sector_state` and `federal_procurement_type`. The handoff probes verified a rejection when either was missing and accepted the fixture with both supplied.
