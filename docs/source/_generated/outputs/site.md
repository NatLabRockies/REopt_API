<!-- GENERATED REFERENCE: DO NOT EDIT -->

**v3 output metadata.** A listed field is not a guarantee that every job returns it.

```{list-table}
:header-rows: 1

* - Field
  - Django type
  - Units
  - Description
  - Source
* - Site.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;CO2
  - FloatField
  - unknown
  - Total tons of CO2e emissions associated with the site's onsite fuel burn in an average year.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;CO2
* - Site.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;CO2&#95;bau
  - FloatField
  - unknown
  - Total tons of CO2 emissions associated with the site's onsite fuel burn in an average year in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;CO2&#95;bau
* - Site.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;NOx
  - FloatField
  - unknown
  - Total tons of NOx emissions associated with the site's onsite fuel burn in an average year.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;NOx
* - Site.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;NOx&#95;bau
  - FloatField
  - unknown
  - Total tons of NOx emissions associated with the site's onsite fuel burn in an average year in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;NOx&#95;bau
* - Site.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;PM25
  - FloatField
  - unknown
  - Total tons of PM2.5 emissions associated with the site's onsite fuel burn in an average year.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;PM25
* - Site.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;PM25&#95;bau
  - FloatField
  - unknown
  - Total tons of PM2.5 emissions associated with the site's onsite fuel burn in an average year in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;PM25&#95;bau
* - Site.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;SO2
  - FloatField
  - unknown
  - Total tons of SO2 emissions associated with the site's onsite fuel burn in an average year.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;SO2
* - Site.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;SO2&#95;bau
  - FloatField
  - unknown
  - Total tons of SO2 emissions associated with the site's onsite fuel burn in an average year in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;SO2&#95;bau
* - Site.annual&#95;emissions&#95;tonnes&#95;CO2
  - FloatField
  - unknown
  - Average annual total tons of emissions associated with the site's grid&#45;purchased electricity and on&#45;site fuel consumption.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;tonnes&#95;CO2
* - Site.annual&#95;emissions&#95;tonnes&#95;CO2&#95;bau
  - FloatField
  - unknown
  - Total tons of CO2e emissions associated with the site's energy consumption in an average year in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;tonnes&#95;CO2&#95;bau
* - Site.annual&#95;emissions&#95;tonnes&#95;NOx
  - FloatField
  - unknown
  - Average annual total tons of emissions associated with the site's grid&#45;purchased electricity and on&#45;site fuel consumption.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;tonnes&#95;NOx
* - Site.annual&#95;emissions&#95;tonnes&#95;NOx&#95;bau
  - FloatField
  - unknown
  - Total tons of NOx emissions associated with the site's energy consumption in an average year in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;tonnes&#95;NOx&#95;bau
* - Site.annual&#95;emissions&#95;tonnes&#95;PM25
  - FloatField
  - unknown
  - Average annual total tons of emissions associated with the site's grid&#45;purchased electricity and on&#45;site fuel consumption.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;tonnes&#95;PM25
* - Site.annual&#95;emissions&#95;tonnes&#95;PM25&#95;bau
  - FloatField
  - unknown
  - Total tons of PM2.5 emissions associated with the site's energy consumption in an average year in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;tonnes&#95;PM25&#95;bau
* - Site.annual&#95;emissions&#95;tonnes&#95;SO2
  - FloatField
  - unknown
  - Average annual total tons of emissions associated with the site's grid&#45;purchased electricity and on&#45;site fuel consumption.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;tonnes&#95;SO2
* - Site.annual&#95;emissions&#95;tonnes&#95;SO2&#95;bau
  - FloatField
  - unknown
  - Total tons of SO2 emissions associated with the site's energy consumption in an average year in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;emissions&#95;tonnes&#95;SO2&#95;bau
* - Site.annual&#95;onsite&#95;renewable&#95;electricity&#95;kwh
  - FloatField
  - unknown
  - Electricity consumption &#40;incl. electric heating/cooling loads&#41; that is derived from on&#45;site renewable resource generation.Calculated as total annual RE electric generation, minus storage losses and curtailment, with the user selecting whether exported renewable generation is included&#41;.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;onsite&#95;renewable&#95;electricity&#95;kwh
* - Site.annual&#95;onsite&#95;renewable&#95;electricity&#95;kwh&#95;bau
  - FloatField
  - unknown
  - Electricity consumption &#40;incl. electric heating/cooling loads&#41; that is derived from on&#45;site renewable resource generation in the BAU case.Calculated as total RE electric generation in the BAU case, minus storage losses and curtailment, with the user selecting whether exported renewable generation is included&#41;.
  - reoptjl/models.py&#58;SiteOutputs.annual&#95;onsite&#95;renewable&#95;electricity&#95;kwh&#95;bau
* - Site.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;CO2
  - FloatField
  - unknown
  - Total tons of CO2e emissions associated with the site's onsite fuel burn over the analysis period.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;CO2
* - Site.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;CO2&#95;bau
  - FloatField
  - unknown
  - Total tons of CO2e emissions associated with the site's onsite fuel burn over the analysis period in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;CO2&#95;bau
* - Site.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;NOx
  - FloatField
  - unknown
  - Total tons of NOx emissions associated with the site's onsite fuel burn over the analysis period.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;NOx
* - Site.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;NOx&#95;bau
  - FloatField
  - unknown
  - Total tons of NOx emissions associated with the site's onsite fuel burn over the analysis period in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;NOx&#95;bau
* - Site.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;PM25
  - FloatField
  - unknown
  - Total tons of PM2.5 emissions associated with the site's onsite fuel burn over the analysis period.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;PM25
* - Site.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;PM25&#95;bau
  - FloatField
  - unknown
  - Total tons of PM2.5 emissions associated with the site's onsite fuel burn over the analysis period in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;PM25&#95;bau
* - Site.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;SO2
  - FloatField
  - unknown
  - Total tons of SO2 emissions associated with the site's onsite fuel burn over the analysis period.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;SO2
* - Site.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;SO2&#95;bau
  - FloatField
  - unknown
  - Total tons of SO2 emissions associated with the site's onsite fuel burn over the analysis period in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;from&#95;fuelburn&#95;tonnes&#95;SO2&#95;bau
* - Site.lifecycle&#95;emissions&#95;reduction&#95;CO2&#95;fraction
  - FloatField
  - unknown
  - Percent reduction in total pounds of carbon dioxide emissions in the optimal case relative to the BAU case
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;reduction&#95;CO2&#95;fraction
* - Site.lifecycle&#95;emissions&#95;tonnes&#95;CO2
  - FloatField
  - unknown
  - Total tons of CO2e emissions associated with the site's energy consumption over the analysis period.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;tonnes&#95;CO2
* - Site.lifecycle&#95;emissions&#95;tonnes&#95;CO2&#95;bau
  - FloatField
  - unknown
  - Total tons of CO2e emissions associated with the site's energy consumption over the analysis period in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;tonnes&#95;CO2&#95;bau
* - Site.lifecycle&#95;emissions&#95;tonnes&#95;NOx
  - FloatField
  - unknown
  - Total tons of NOx emissions associated with the site's energy consumption over the analysis period.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;tonnes&#95;NOx
* - Site.lifecycle&#95;emissions&#95;tonnes&#95;NOx&#95;bau
  - FloatField
  - unknown
  - Total tons of NOx emissions associated with the site's energy consumption over the analysis period in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;tonnes&#95;NOx&#95;bau
* - Site.lifecycle&#95;emissions&#95;tonnes&#95;PM25
  - FloatField
  - unknown
  - Total tons of PM2.5 emissions associated with the site's energy consumption over the analysis period.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;tonnes&#95;PM25
* - Site.lifecycle&#95;emissions&#95;tonnes&#95;PM25&#95;bau
  - FloatField
  - unknown
  - Total tons of PM2.5 emissions associated with the site's energy consumption over the analysis period in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;tonnes&#95;PM25&#95;bau
* - Site.lifecycle&#95;emissions&#95;tonnes&#95;SO2
  - FloatField
  - unknown
  - Total tons of SO2 emissions associated with the site's energy consumption over the analysis period.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;tonnes&#95;SO2
* - Site.lifecycle&#95;emissions&#95;tonnes&#95;SO2&#95;bau
  - FloatField
  - unknown
  - Total tons of SO2 emissions associated with the site's energy consumption over the analysis period in the BAU case.
  - reoptjl/models.py&#58;SiteOutputs.lifecycle&#95;emissions&#95;tonnes&#95;SO2&#95;bau
* - Site.onsite&#95;and&#95;grid&#95;renewable&#95;electricity&#95;fraction&#95;of&#95;elec&#95;load
  - FloatField
  - unknown
  - Calculation is the same as onsite&#95;renewable&#95;electricity&#95;fraction&#95;of&#95;elec&#95;load, but additionally includes the renewable energycontent of grid&#45;purchased electricity, accounting for any battery efficiency losses.
  - reoptjl/models.py&#58;SiteOutputs.onsite&#95;and&#95;grid&#95;renewable&#95;electricity&#95;fraction&#95;of&#95;elec&#95;load
* - Site.onsite&#95;and&#95;grid&#95;renewable&#95;electricity&#95;fraction&#95;of&#95;elec&#95;load&#95;bau
  - FloatField
  - unknown
  - Calculation is the same as onsite&#95;renewable&#95;electricity&#95;fraction&#95;of&#95;elec&#95;load&#95;bau, but additionally includes the renewable energycontent of grid&#45;purchased electricity, accounting for any battery efficiency losses.
  - reoptjl/models.py&#58;SiteOutputs.onsite&#95;and&#95;grid&#95;renewable&#95;electricity&#95;fraction&#95;of&#95;elec&#95;load&#95;bau
* - Site.onsite&#95;and&#95;grid&#95;renewable&#95;energy&#95;fraction&#95;of&#95;total&#95;load
  - FloatField
  - unknown
  - Calculation is the same as onsite&#95;renewable&#95;energy&#95;fraction&#95;of&#95;total&#95;load, but additionally includes the renewable energycontent of grid&#45;purchased electricity, accounting for any battery efficiency losses.
  - reoptjl/models.py&#58;SiteOutputs.onsite&#95;and&#95;grid&#95;renewable&#95;energy&#95;fraction&#95;of&#95;total&#95;load
* - Site.onsite&#95;and&#95;grid&#95;renewable&#95;energy&#95;fraction&#95;of&#95;total&#95;load&#95;bau
  - FloatField
  - unknown
  - Calculation is the same as onsite&#95;renewable&#95;energy&#95;fraction&#95;of&#95;total&#95;load&#95;bau, but additionally includes the renewable energycontent of grid&#45;purchased electricity, accounting for any battery efficiency losses.
  - reoptjl/models.py&#58;SiteOutputs.onsite&#95;and&#95;grid&#95;renewable&#95;energy&#95;fraction&#95;of&#95;total&#95;load&#95;bau
* - Site.onsite&#95;renewable&#95;electricity&#95;fraction&#95;of&#95;elec&#95;load
  - FloatField
  - unknown
  - Portion of electricity consumption &#40;incl. electric heating/cooling loads&#41; that is derived from on&#45;site renewable resource generation.Calculated as total annual RE electric generation, minus storage losses and curtailment, with the user selecting whether exported renewable generation is included, divided by total annual electric consumption.
  - reoptjl/models.py&#58;SiteOutputs.onsite&#95;renewable&#95;electricity&#95;fraction&#95;of&#95;elec&#95;load
* - Site.onsite&#95;renewable&#95;electricity&#95;fraction&#95;of&#95;elec&#95;load&#95;bau
  - FloatField
  - unknown
  - Electricity consumption &#40;incl. electric heating/cooling loads&#41; that is derived from on&#45;site renewable resource generation in the BAU case.Calculated as total annual RE electric generation in the BAU case, minus storage losses and curtailment, with the user selecting whether exported renewable generation is included, divided by total annual electric consumption.
  - reoptjl/models.py&#58;SiteOutputs.onsite&#95;renewable&#95;electricity&#95;fraction&#95;of&#95;elec&#95;load&#95;bau
* - Site.onsite&#95;renewable&#95;energy&#95;fraction&#95;of&#95;total&#95;load
  - FloatField
  - unknown
  - Portion of annual total energy consumption that is derived from on&#45;site renewable resource generation.The numerator is calculated as total annual RE electricity consumption &#40;calculation described for annual&#95;onsite&#95;renewable&#95;electricity&#95;kwh output&#41;,plus total annual thermal energy content of steam/hot water generated from renewable fuels &#40;non&#45;electrified heat loads&#41;.The thermal energy content is calculated as total energy content of steam/hot water generation from renewable fuels,minus waste heat generated by renewable fuels, minus any applicable hot water thermal energy storage efficiency losses.The denominator is calculated as total annual electricity consumption plus total annual thermal steam/hot water load.
  - reoptjl/models.py&#58;SiteOutputs.onsite&#95;renewable&#95;energy&#95;fraction&#95;of&#95;total&#95;load
* - Site.onsite&#95;renewable&#95;energy&#95;fraction&#95;of&#95;total&#95;load&#95;bau
  - FloatField
  - unknown
  - Portion of annual total energy consumption that is derived from on&#45;site renewable resource generation in the BAU case.The numerator is calculated as total annual RE electricity consumption &#40;calculation described for annual&#95;onsite&#95;renewable&#95;electricity&#95;kwh&#95;bau output&#41;,plus total annual thermal energy content of steam/hot water generated from renewable fuels &#40;non&#45;electrified heat loads&#41;.The thermal energy content is calculated as total energy content of steam/hot water generation from renewable fuels,minus waste heat generated by renewable fuels, minus any applicable hot water thermal energy storage efficiency losses.The denominator is calculated as total annual electricity consumption plus total annual thermal steam/hot water load.
  - reoptjl/models.py&#58;SiteOutputs.onsite&#95;renewable&#95;energy&#95;fraction&#95;of&#95;total&#95;load&#95;bau
```
