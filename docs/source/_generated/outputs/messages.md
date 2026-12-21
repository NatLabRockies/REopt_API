<!-- GENERATED REFERENCE: DO NOT EDIT -->

**v3 output metadata.** A listed field is not a guarantee that every job returns it.

```{list-table}
:header-rows: 1

* - Field
  - Django type
  - Units
  - Description
  - Source
* - Messages.errors
  - ArrayField
  - unknown
  - No description is declared in v3 metadata.
  - reoptjl/models.py&#58;REoptjlMessageOutputs.errors
* - Messages.has&#95;stacktrace
  - BooleanField
  - unitless
  - REopt.jl can return a handled error with corrective instructions or an unhandled error with a stacktrace of what went wrong for further insepction.This field is True if the error message has a stacktrace, otherwise False.
  - reoptjl/models.py&#58;REoptjlMessageOutputs.has&#95;stacktrace
* - Messages.warnings
  - ArrayField
  - unknown
  - No description is declared in v3 metadata.
  - reoptjl/models.py&#58;REoptjlMessageOutputs.warnings
```
