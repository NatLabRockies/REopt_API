# Generator: installed cost

**Draft layout preview.** The cost cases were checked against the v3 API validator using a disposable database. This page is not yet a generated reference.

## Input and units

`Generator.installed_cost_per_kw` is the installed diesel generator cost per kilowatt of capacity. The [API field definition](https://github.com/NatLabRockies/REopt_API/blob/v3.25.0/reoptjl/models.py#L4157-L4165) accepts values from 0 to 100,000 USD/kW.

## When the input is omitted

The API does not assign a single default to this field. During validation, it selects a cost using the site's grid status and the generator's operating mode.

```{list-table}
:header-rows: 1
:widths: 70 30

* - Scenario
  - Default (USD/kW)
* - Grid-connected, outage-only operation
  - 650
* - Grid-connected, operation not limited to outages
  - 800
* - Off-grid
  - 880
```

In the [API validator](https://github.com/NatLabRockies/REopt_API/blob/v3.25.0/reoptjl/validators.py#L522-L529), this defaulting rule only runs when the cost is unset. It does not replace an explicit zero. This page does not describe standalone Julia defaults or Web Tool prefills.
