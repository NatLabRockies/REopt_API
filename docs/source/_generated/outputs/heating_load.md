<!-- GENERATED REFERENCE: DO NOT EDIT -->

**v3 output metadata.** A listed field is not a guarantee that every job returns it.

```{list-table}
:header-rows: 1

* - Field
  - Django type
  - Units
  - Description
  - Source
* - HeatingLoad.annual&#95;calculated&#95;dhw&#95;boiler&#95;fuel&#95;load&#95;mmbtu
  - FloatField
  - unknown
  - Annual site DHW boiler fuel load &#91;MMBTU&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.annual&#95;calculated&#95;dhw&#95;boiler&#95;fuel&#95;load&#95;mmbtu
* - HeatingLoad.annual&#95;calculated&#95;dhw&#95;thermal&#95;load&#95;mmbtu
  - FloatField
  - unknown
  - Annual site DHW load &#91;MMBTU&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.annual&#95;calculated&#95;dhw&#95;thermal&#95;load&#95;mmbtu
* - HeatingLoad.annual&#95;calculated&#95;process&#95;heat&#95;boiler&#95;fuel&#95;load&#95;mmbtu
  - FloatField
  - unknown
  - Annual site process heat boiler fuel load &#91;MMBTU&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.annual&#95;calculated&#95;process&#95;heat&#95;boiler&#95;fuel&#95;load&#95;mmbtu
* - HeatingLoad.annual&#95;calculated&#95;process&#95;heat&#95;thermal&#95;load&#95;mmbtu
  - FloatField
  - unknown
  - Annual site process heat load &#91;MMBTU&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.annual&#95;calculated&#95;process&#95;heat&#95;thermal&#95;load&#95;mmbtu
* - HeatingLoad.annual&#95;calculated&#95;space&#95;heating&#95;boiler&#95;fuel&#95;load&#95;mmbtu
  - FloatField
  - unknown
  - Annual site space heating boiler fuel load &#91;MMBTU&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.annual&#95;calculated&#95;space&#95;heating&#95;boiler&#95;fuel&#95;load&#95;mmbtu
* - HeatingLoad.annual&#95;calculated&#95;space&#95;heating&#95;thermal&#95;load&#95;mmbtu
  - FloatField
  - unknown
  - Annual site space heating load &#91;MMBTU&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.annual&#95;calculated&#95;space&#95;heating&#95;thermal&#95;load&#95;mmbtu
* - HeatingLoad.annual&#95;calculated&#95;total&#95;heating&#95;boiler&#95;fuel&#95;load&#95;mmbtu
  - FloatField
  - unknown
  - Annual site total heating boiler fuel load &#91;MMBTU&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.annual&#95;calculated&#95;total&#95;heating&#95;boiler&#95;fuel&#95;load&#95;mmbtu
* - HeatingLoad.annual&#95;calculated&#95;total&#95;heating&#95;thermal&#95;load&#95;mmbtu
  - FloatField
  - unknown
  - Annual site total heating load &#91;MMBTU&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.annual&#95;calculated&#95;total&#95;heating&#95;thermal&#95;load&#95;mmbtu
* - HeatingLoad.annual&#95;emissions&#95;from&#95;unaddressable&#95;heating&#95;load&#95;tonnes&#95;CO2
  - FloatField
  - unknown
  - Annual site total unaddressable heating fuel climate CO2 emissions &#91;tonnes&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.annual&#95;emissions&#95;from&#95;unaddressable&#95;heating&#95;load&#95;tonnes&#95;CO2
* - HeatingLoad.annual&#95;total&#95;unaddressable&#95;heating&#95;load&#95;mmbtu
  - FloatField
  - unknown
  - Annual site total unaddressable heating fuel &#91;MMBTU&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.annual&#95;total&#95;unaddressable&#95;heating&#95;load&#95;mmbtu
* - HeatingLoad.dhw&#95;boiler&#95;fuel&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Hourly domestic hot water boiler fuel load &#91;MMBTU/hr&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.dhw&#95;boiler&#95;fuel&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
* - HeatingLoad.dhw&#95;thermal&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Hourly domestic hot water load &#91;MMBTU/hr&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.dhw&#95;thermal&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
* - HeatingLoad.process&#95;heat&#95;boiler&#95;fuel&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Hourly process heat boiler fuel load &#91;MMBTU/hr&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.process&#95;heat&#95;boiler&#95;fuel&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
* - HeatingLoad.process&#95;heat&#95;thermal&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Hourly process heat load &#91;MMBTU/hr&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.process&#95;heat&#95;thermal&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
* - HeatingLoad.space&#95;heating&#95;boiler&#95;fuel&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Hourly space heating boiler fuel load &#91;MMBTU/hr&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.space&#95;heating&#95;boiler&#95;fuel&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
* - HeatingLoad.space&#95;heating&#95;thermal&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Hourly space heating load &#91;MMBTU/hr&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.space&#95;heating&#95;thermal&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
* - HeatingLoad.total&#95;heating&#95;boiler&#95;fuel&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Hourly total boiler fuel load &#91;MMBTU/hr&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.total&#95;heating&#95;boiler&#95;fuel&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
* - HeatingLoad.total&#95;heating&#95;thermal&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
  - ArrayField
  - unknown
  - Hourly total heating load &#91;MMBTU/hr&#93;
  - reoptjl/models.py&#58;HeatingLoadOutputs.total&#95;heating&#95;thermal&#95;load&#95;series&#95;mmbtu&#95;per&#95;hour
```
