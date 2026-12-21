<!-- GENERATED REFERENCE: DO NOT EDIT -->

**v3 output metadata.** A listed field is not a guarantee that every job returns it.

```{list-table}
:header-rows: 1

* - Field
  - Django type
  - Units
  - Description
  - Source
* - ElectricUtility.annual&#95;emissions&#95;tonnes&#95;CO2
  - FloatField
  - unknown
  - Total tons of CO2 emissions associated with the site's grid&#45;purchased electricity in an average year. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.annual&#95;emissions&#95;tonnes&#95;CO2
* - ElectricUtility.annual&#95;emissions&#95;tonnes&#95;CO2&#95;bau
  - FloatField
  - unknown
  - Total tons of CO2 emissions associated with the site's grid&#45;purchased electricity in an average year in the BAU case. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.annual&#95;emissions&#95;tonnes&#95;CO2&#95;bau
* - ElectricUtility.annual&#95;emissions&#95;tonnes&#95;NOx
  - FloatField
  - unknown
  - Total tons of NOx emissions associated with the site's grid&#45;purchased electricity in an average year. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.annual&#95;emissions&#95;tonnes&#95;NOx
* - ElectricUtility.annual&#95;emissions&#95;tonnes&#95;NOx&#95;bau
  - FloatField
  - unknown
  - Total tons of NOx emissions associated with the site's grid&#45;purchased electricity in an average year in the BAU case. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.annual&#95;emissions&#95;tonnes&#95;NOx&#95;bau
* - ElectricUtility.annual&#95;emissions&#95;tonnes&#95;PM25
  - FloatField
  - unknown
  - Total tons of PM2.5 emissions associated with the site's grid&#45;purchased electricity in an average year. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.annual&#95;emissions&#95;tonnes&#95;PM25
* - ElectricUtility.annual&#95;emissions&#95;tonnes&#95;PM25&#95;bau
  - FloatField
  - unknown
  - Total tons of PM2.5 emissions associated with the site's grid&#45;purchased electricity in an average year in the BAU case. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.annual&#95;emissions&#95;tonnes&#95;PM25&#95;bau
* - ElectricUtility.annual&#95;emissions&#95;tonnes&#95;SO2
  - FloatField
  - unknown
  - Total tons of CO2 emissions associated with the site's grid&#45;purchased electricity in an average year. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.annual&#95;emissions&#95;tonnes&#95;SO2
* - ElectricUtility.annual&#95;emissions&#95;tonnes&#95;SO2&#95;bau
  - FloatField
  - unknown
  - Total tons of SO2 emissions associated with the site's grid&#45;purchased electricity in an average year in the BAU case. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.annual&#95;emissions&#95;tonnes&#95;SO2&#95;bau
* - ElectricUtility.annual&#95;energy&#95;supplied&#95;kwh
  - FloatField
  - unknown
  - Average annual energy supplied from grid to load
  - reoptjl/models.py&#58;ElectricUtilityOutputs.annual&#95;energy&#95;supplied&#95;kwh
* - ElectricUtility.annual&#95;energy&#95;supplied&#95;kwh&#95;bau
  - FloatField
  - unknown
  - Average annual energy supplied from grid to load
  - reoptjl/models.py&#58;ElectricUtilityOutputs.annual&#95;energy&#95;supplied&#95;kwh&#95;bau
* - ElectricUtility.annual&#95;renewable&#95;electricity&#95;supplied&#95;kwh
  - FloatField
  - unknown
  - Total renewable electricity supplied from the grid in an average year.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.annual&#95;renewable&#95;electricity&#95;supplied&#95;kwh
* - ElectricUtility.annual&#95;renewable&#95;electricity&#95;supplied&#95;kwh&#95;bau
  - FloatField
  - unknown
  - Total renewable electricity supplied from the grid in an average year.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.annual&#95;renewable&#95;electricity&#95;supplied&#95;kwh&#95;bau
* - ElectricUtility.avert&#95;emissions&#95;region
  - TextField
  - unknown
  - Name of the AVERT emissions region to use. Options are&#58; 'California', 'Central', 'Florida', 'Mid&#45;Atlantic', 'Midwest', 'Carolinas', 'New England', 'Northwest', 'New York', 'Rocky Mountains', 'Southeast', 'Southwest', 'Tennessee', 'Texas', 'Alaska', 'Hawaii &#40;except Oahu&#41;', 'Hawaii &#40;Oahu&#41;'. If emissions&#95;factor&#95;series&#95;lb&#95;&#60;pollutant&#62;&#95;per&#95;kwh inputs are not provided, avert&#95;emissions&#95;region overrides latitude and longitude in determining emissions factors.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.avert&#95;emissions&#95;region
* - ElectricUtility.cambium&#95;region
  - TextField
  - unknown
  - Name of the Cambium emissions region used for climate emissions for grid electricity. Determined from site longitude and latitude and the cambium&#95;location&#95;type if custom emissions&#95;factor&#95;series&#95;lb&#95;CO2&#95;per&#95;kwh not provided and co2&#95;from&#95;avert is false.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.cambium&#95;region
* - ElectricUtility.distance&#95;to&#95;avert&#95;emissions&#95;region&#95;meters
  - FloatField
  - unknown
  - Distance in meters from the site to the nearest AVERT emissions region.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.distance&#95;to&#95;avert&#95;emissions&#95;region&#95;meters
* - ElectricUtility.electric&#95;to&#95;load&#95;series&#95;kw
  - ArrayField
  - unknown
  - Optimal average annual grid to load time series
  - reoptjl/models.py&#58;ElectricUtilityOutputs.electric&#95;to&#95;load&#95;series&#95;kw
* - ElectricUtility.electric&#95;to&#95;load&#95;series&#95;kw&#95;bau
  - ArrayField
  - unknown
  - Business as usual average annual grid to load time series
  - reoptjl/models.py&#58;ElectricUtilityOutputs.electric&#95;to&#95;load&#95;series&#95;kw&#95;bau
* - ElectricUtility.electric&#95;to&#95;storage&#95;series&#95;kw
  - ArrayField
  - unknown
  - Optimal average annual grid to battery time series
  - reoptjl/models.py&#58;ElectricUtilityOutputs.electric&#95;to&#95;storage&#95;series&#95;kw
* - ElectricUtility.lifecycle&#95;emissions&#95;tonnes&#95;CO2
  - FloatField
  - unknown
  - Total tons of CO2 emissions associated with the site's grid&#45;purchased electricity over the analysis period. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.lifecycle&#95;emissions&#95;tonnes&#95;CO2
* - ElectricUtility.lifecycle&#95;emissions&#95;tonnes&#95;CO2&#95;bau
  - FloatField
  - unknown
  - Total tons of CO2 emissions associated with the site's grid&#45;purchased electricity over the analysis period in the BAU case. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.lifecycle&#95;emissions&#95;tonnes&#95;CO2&#95;bau
* - ElectricUtility.lifecycle&#95;emissions&#95;tonnes&#95;NOx
  - FloatField
  - unknown
  - Total tons of NOx emissions associated with the site's grid&#45;purchased electricity over the analysis period. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.lifecycle&#95;emissions&#95;tonnes&#95;NOx
* - ElectricUtility.lifecycle&#95;emissions&#95;tonnes&#95;NOx&#95;bau
  - FloatField
  - unknown
  - Total tons of NOx emissions associated with the site's grid&#45;purchased electricity over the analysis period in the BAU case. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.lifecycle&#95;emissions&#95;tonnes&#95;NOx&#95;bau
* - ElectricUtility.lifecycle&#95;emissions&#95;tonnes&#95;PM25
  - FloatField
  - unknown
  - Total tons of PM2.5 emissions associated with the site's grid&#45;purchased electricity over the analysis period. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.lifecycle&#95;emissions&#95;tonnes&#95;PM25
* - ElectricUtility.lifecycle&#95;emissions&#95;tonnes&#95;PM25&#95;bau
  - FloatField
  - unknown
  - Total tons of PM2.5 emissions associated with the site's grid&#45;purchased electricity over the analysis period in the BAU case. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.lifecycle&#95;emissions&#95;tonnes&#95;PM25&#95;bau
* - ElectricUtility.lifecycle&#95;emissions&#95;tonnes&#95;SO2
  - FloatField
  - unknown
  - Total tons of CO2 emissions associated with the site's grid&#45;purchased electricity over the analysis period. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.lifecycle&#95;emissions&#95;tonnes&#95;SO2
* - ElectricUtility.lifecycle&#95;emissions&#95;tonnes&#95;SO2&#95;bau
  - FloatField
  - unknown
  - Total tons of SO2 emissions associated with the site's grid&#45;purchased electricity over the analysis period in the BAU case. If include&#95;exported&#95;elec&#95;emissions&#95;in&#95;total is False, this value only reflects grid purchaes. Otherwise, it accounts for emissions offset from any export to the grid.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.lifecycle&#95;emissions&#95;tonnes&#95;SO2&#95;bau
* - ElectricUtility.peak&#95;grid&#95;demand&#95;kw
  - FloatField
  - unknown
  - Maximum grid demand calculated as the maximum of &#40;electric&#95;to&#95;load&#95;series&#95;kw .&#43; electric&#95;to&#95;storage&#95;series&#95;kw&#41;.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.peak&#95;grid&#95;demand&#95;kw
* - ElectricUtility.peak&#95;grid&#95;demand&#95;kw&#95;bau
  - FloatField
  - unknown
  - Maximum grid demand in the BAU case calculated as the maximum of electric&#95;to&#95;load&#95;series&#95;kw.
  - reoptjl/models.py&#58;ElectricUtilityOutputs.peak&#95;grid&#95;demand&#95;kw&#95;bau
```
