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
* - Meta.address
  - TextField
  - unknown
  - Optional user defined address &#40;street address, city, state or zip code&#41;
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - API only&#58; User&#45;provided job metadata; no standalone scenario constructor is mapped.
  - reoptjl/models.py&#58;UserProvidedMeta.address
* - Meta.description
  - TextField
  - unknown
  - Optional user defined description.
  - Not declared
  - Not declared
  - No value assigned at this stage.
  - API only&#58; User&#45;provided job metadata; no standalone scenario constructor is mapped.
  - reoptjl/models.py&#58;UserProvidedMeta.description
```
