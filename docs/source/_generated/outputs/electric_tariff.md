<!-- GENERATED REFERENCE: DO NOT EDIT -->

**v3 output metadata.** A listed field is not a guarantee that every job returns it.

```{list-table}
:header-rows: 1

* - Field
  - Django type
  - Units
  - Description
  - Source
* - ElectricTariff.demand&#95;rate&#95;average&#95;series
  - ArrayField
  - unknown
  - Series of average &#40;across tiers&#41; demand rates for each timestep in year one.
  - reoptjl/models.py&#58;ElectricTariffOutputs.demand&#95;rate&#95;average&#95;series
* - ElectricTariff.energy&#95;cost&#95;series&#95;before&#95;tax
  - JSONField
  - unknown
  - Series of cost of power purchased from grid to serve load in each timestep, by Tier&#95;i.
  - reoptjl/models.py&#58;ElectricTariffOutputs.energy&#95;cost&#95;series&#95;before&#95;tax
* - ElectricTariff.energy&#95;cost&#95;series&#95;before&#95;tax&#95;bau
  - JSONField
  - unknown
  - Business as usual series of cost of power purchased from grid to serve load in each timestep, by Tier&#95;i.
  - reoptjl/models.py&#58;ElectricTariffOutputs.energy&#95;cost&#95;series&#95;before&#95;tax&#95;bau
* - ElectricTariff.energy&#95;rate&#95;average&#95;series
  - ArrayField
  - unknown
  - Series of average &#40;across tiers&#41; energy rates for each timestep in year one.
  - reoptjl/models.py&#58;ElectricTariffOutputs.energy&#95;rate&#95;average&#95;series
* - ElectricTariff.energy&#95;rate&#95;series
  - JSONField
  - unknown
  - Series of billed energy rates for each timestep in year one.
  - reoptjl/models.py&#58;ElectricTariffOutputs.energy&#95;rate&#95;series
* - ElectricTariff.energy&#95;rate&#95;tier&#95;limits
  - JSONField
  - unknown
  - Energy rate tier limits
  - reoptjl/models.py&#58;ElectricTariffOutputs.energy&#95;rate&#95;tier&#95;limits
* - ElectricTariff.facility&#95;demand&#95;monthly&#95;rate&#95;series
  - JSONField
  - unknown
  - Facility &#40;not dependent on TOU&#41; demand charge rates by Tier&#95;i
  - reoptjl/models.py&#58;ElectricTariffOutputs.facility&#95;demand&#95;monthly&#95;rate&#95;series
* - ElectricTariff.facility&#95;demand&#95;monthly&#95;rate&#95;tier&#95;limits
  - JSONField
  - unknown
  - Facility &#40;not dependent on TOU&#41; demand charge tier limits
  - reoptjl/models.py&#58;ElectricTariffOutputs.facility&#95;demand&#95;monthly&#95;rate&#95;tier&#95;limits
* - ElectricTariff.lifecycle&#95;chp&#95;standby&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Optimal life cycle standby charge cost incurred by CHP, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;chp&#95;standby&#95;cost&#95;after&#95;tax
* - ElectricTariff.lifecycle&#95;coincident&#95;peak&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Optimal total coincident peak charges over the analysis period, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;coincident&#95;peak&#95;cost&#95;after&#95;tax
* - ElectricTariff.lifecycle&#95;coincident&#95;peak&#95;cost&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual life cycle coincident peak charges, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;coincident&#95;peak&#95;cost&#95;after&#95;tax&#95;bau
* - ElectricTariff.lifecycle&#95;demand&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Optimal life cycle utility demand cost, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;demand&#95;cost&#95;after&#95;tax
* - ElectricTariff.lifecycle&#95;demand&#95;cost&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual life cycle lifecycle utility demand cost, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;demand&#95;cost&#95;after&#95;tax&#95;bau
* - ElectricTariff.lifecycle&#95;energy&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Optimal life cycle utility energy cost, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;energy&#95;cost&#95;after&#95;tax
* - ElectricTariff.lifecycle&#95;energy&#95;cost&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual life cycle utility energy cost, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;energy&#95;cost&#95;after&#95;tax&#95;bau
* - ElectricTariff.lifecycle&#95;export&#95;benefit&#95;after&#95;tax
  - FloatField
  - unknown
  - Optimal life cycle value of exported energy, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;export&#95;benefit&#95;after&#95;tax
* - ElectricTariff.lifecycle&#95;export&#95;benefit&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual life cycle value of exported energy, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;export&#95;benefit&#95;after&#95;tax&#95;bau
* - ElectricTariff.lifecycle&#95;fixed&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Optimal life cycle utility fixed cost, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;fixed&#95;cost&#95;after&#95;tax
* - ElectricTariff.lifecycle&#95;fixed&#95;cost&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual life cycle utility fixed cost, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;fixed&#95;cost&#95;after&#95;tax&#95;bau
* - ElectricTariff.lifecycle&#95;min&#95;charge&#95;adder&#95;after&#95;tax
  - FloatField
  - unknown
  - Optimal life cycle utility minimum charge adder, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;min&#95;charge&#95;adder&#95;after&#95;tax
* - ElectricTariff.lifecycle&#95;min&#95;charge&#95;adder&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual life cycle utility minimum charge adder, after&#45;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.lifecycle&#95;min&#95;charge&#95;adder&#95;after&#95;tax&#95;bau
* - ElectricTariff.monthly&#95;demand&#95;cost&#95;series&#95;before&#95;tax
  - ArrayField
  - unknown
  - Series of total &#40;facility and TOU for all tiers&#41; monthly demand charges for each month.
  - reoptjl/models.py&#58;ElectricTariffOutputs.monthly&#95;demand&#95;cost&#95;series&#95;before&#95;tax
* - ElectricTariff.monthly&#95;demand&#95;cost&#95;series&#95;before&#95;tax&#95;bau
  - ArrayField
  - unknown
  - Business as usual series of total &#40;facility and TOU for all tiers&#41; monthly demand charges for each month.
  - reoptjl/models.py&#58;ElectricTariffOutputs.monthly&#95;demand&#95;cost&#95;series&#95;before&#95;tax&#95;bau
* - ElectricTariff.monthly&#95;energy&#95;cost&#95;series&#95;before&#95;tax
  - ArrayField
  - unknown
  - Series of monthly cost of power purchased from grid to serve loads.
  - reoptjl/models.py&#58;ElectricTariffOutputs.monthly&#95;energy&#95;cost&#95;series&#95;before&#95;tax
* - ElectricTariff.monthly&#95;energy&#95;cost&#95;series&#95;before&#95;tax&#95;bau
  - ArrayField
  - unknown
  - Business as usual series of monthly cost of power purchased from grid to serve loads.
  - reoptjl/models.py&#58;ElectricTariffOutputs.monthly&#95;energy&#95;cost&#95;series&#95;before&#95;tax&#95;bau
* - ElectricTariff.monthly&#95;facility&#95;demand&#95;cost&#95;series&#95;before&#95;tax
  - ArrayField
  - unknown
  - Series of total &#40;all tiers&#41; monthly facility demand charges by month.
  - reoptjl/models.py&#58;ElectricTariffOutputs.monthly&#95;facility&#95;demand&#95;cost&#95;series&#95;before&#95;tax
* - ElectricTariff.monthly&#95;facility&#95;demand&#95;cost&#95;series&#95;before&#95;tax&#95;bau
  - ArrayField
  - unknown
  - Business as usual series of total &#40;all tiers&#41; monthly facility demand charges by month.
  - reoptjl/models.py&#58;ElectricTariffOutputs.monthly&#95;facility&#95;demand&#95;cost&#95;series&#95;before&#95;tax&#95;bau
* - ElectricTariff.monthly&#95;fixed&#95;cost&#95;series&#95;before&#95;tax
  - ArrayField
  - unknown
  - Year one fixed utility costs for each month.
  - reoptjl/models.py&#58;ElectricTariffOutputs.monthly&#95;fixed&#95;cost&#95;series&#95;before&#95;tax
* - ElectricTariff.monthly&#95;fixed&#95;cost&#95;series&#95;before&#95;tax&#95;bau
  - ArrayField
  - unknown
  - Business as usual year one fixed utility costs for each month.
  - reoptjl/models.py&#58;ElectricTariffOutputs.monthly&#95;fixed&#95;cost&#95;series&#95;before&#95;tax&#95;bau
* - ElectricTariff.monthly&#95;tou&#95;demand&#95;cost&#95;series&#95;before&#95;tax
  - ArrayField
  - unknown
  - Series of total time&#45;of&#45;use demand charges for each month.
  - reoptjl/models.py&#58;ElectricTariffOutputs.monthly&#95;tou&#95;demand&#95;cost&#95;series&#95;before&#95;tax
* - ElectricTariff.monthly&#95;tou&#95;demand&#95;cost&#95;series&#95;before&#95;tax&#95;bau
  - ArrayField
  - unknown
  - Business as usual series of total time&#45;of&#45;use demand charges for each month.
  - reoptjl/models.py&#58;ElectricTariffOutputs.monthly&#95;tou&#95;demand&#95;cost&#95;series&#95;before&#95;tax&#95;bau
* - ElectricTariff.tou&#95;demand&#95;metrics
  - JSONField
  - unknown
  - Dictionary of TOU demand metrics, including month, tier, demand&#95;rate, measured&#95;tou&#95;peak&#95;demand, and demand&#95;charge&#95;before&#95;tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.tou&#95;demand&#95;metrics
* - ElectricTariff.tou&#95;demand&#95;rate&#95;series
  - JSONField
  - unknown
  - Series of demand rates by Tier&#95;i for each timestep.
  - reoptjl/models.py&#58;ElectricTariffOutputs.tou&#95;demand&#95;rate&#95;series
* - ElectricTariff.tou&#95;demand&#95;rate&#95;tier&#95;limits
  - JSONField
  - unknown
  - TOU demand rate tier limits
  - reoptjl/models.py&#58;ElectricTariffOutputs.tou&#95;demand&#95;rate&#95;tier&#95;limits
* - ElectricTariff.year&#95;one&#95;bill&#95;after&#95;tax
  - FloatField
  - unknown
  - Optimal year one utility bill, after tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;bill&#95;after&#95;tax
* - ElectricTariff.year&#95;one&#95;bill&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual year one utility bill, after tax
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;bill&#95;after&#95;tax&#95;bau
* - ElectricTariff.year&#95;one&#95;bill&#95;before&#95;tax
  - FloatField
  - unknown
  - Optimal year one utility bill
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;bill&#95;before&#95;tax
* - ElectricTariff.year&#95;one&#95;bill&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual year one utility bill
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;bill&#95;before&#95;tax&#95;bau
* - ElectricTariff.year&#95;one&#95;chp&#95;standby&#95;cost&#95;before&#95;tax
  - FloatField
  - unknown
  - Optimal year one standby charge cost incurred by CHP
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;chp&#95;standby&#95;cost&#95;before&#95;tax
* - ElectricTariff.year&#95;one&#95;coincident&#95;peak&#95;cost&#95;before&#95;tax
  - FloatField
  - unknown
  - Optimal year one coincident peak charges
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;coincident&#95;peak&#95;cost&#95;before&#95;tax
* - ElectricTariff.year&#95;one&#95;coincident&#95;peak&#95;cost&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual year one coincident peak charges
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;coincident&#95;peak&#95;cost&#95;before&#95;tax&#95;bau
* - ElectricTariff.year&#95;one&#95;demand&#95;cost&#95;before&#95;tax
  - FloatField
  - unknown
  - Optimal year one utility demand cost
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;demand&#95;cost&#95;before&#95;tax
* - ElectricTariff.year&#95;one&#95;demand&#95;cost&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual year one utility demand cost
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;demand&#95;cost&#95;before&#95;tax&#95;bau
* - ElectricTariff.year&#95;one&#95;energy&#95;cost&#95;before&#95;tax
  - FloatField
  - unknown
  - Optimal year one utility energy cost
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;energy&#95;cost&#95;before&#95;tax
* - ElectricTariff.year&#95;one&#95;energy&#95;cost&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual year one utility energy cost
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;energy&#95;cost&#95;before&#95;tax&#95;bau
* - ElectricTariff.year&#95;one&#95;export&#95;benefit&#95;after&#95;tax
  - FloatField
  - unknown
  - Optimal year one value of exported energy, after tax. A positive value indicates a benefit.
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;export&#95;benefit&#95;after&#95;tax
* - ElectricTariff.year&#95;one&#95;export&#95;benefit&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual year one value of exported energy, after tax. A positive value indicates a benefit.
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;export&#95;benefit&#95;after&#95;tax&#95;bau
* - ElectricTariff.year&#95;one&#95;export&#95;benefit&#95;before&#95;tax
  - FloatField
  - unknown
  - Optimal year one value of exported energy. A positive value indicates a benefit.
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;export&#95;benefit&#95;before&#95;tax
* - ElectricTariff.year&#95;one&#95;export&#95;benefit&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual year one value of exported energy. A positive value indicates a benefit.
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;export&#95;benefit&#95;before&#95;tax&#95;bau
* - ElectricTariff.year&#95;one&#95;fixed&#95;cost&#95;before&#95;tax
  - FloatField
  - unknown
  - Optimal year one utility fixed cost
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;fixed&#95;cost&#95;before&#95;tax
* - ElectricTariff.year&#95;one&#95;fixed&#95;cost&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual year one utility fixed cost
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;fixed&#95;cost&#95;before&#95;tax&#95;bau
* - ElectricTariff.year&#95;one&#95;min&#95;charge&#95;adder&#95;before&#95;tax
  - FloatField
  - unknown
  - Optimal year one utility minimum charge adder
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;min&#95;charge&#95;adder&#95;before&#95;tax
* - ElectricTariff.year&#95;one&#95;min&#95;charge&#95;adder&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business as usual year one utility minimum charge adder
  - reoptjl/models.py&#58;ElectricTariffOutputs.year&#95;one&#95;min&#95;charge&#95;adder&#95;before&#95;tax&#95;bau
```
