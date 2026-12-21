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
* - Settings.add&#95;soc&#95;incentive
  - BooleanField
  - unitless
  - If True, then a small incentive to keep the battery's state of charge high is added to the objective of the optimization.
  - true
  - Not declared
  - true
  - true
  - reoptjl/models.py&#58;Settings.add&#95;soc&#95;incentive
* - Settings.include&#95;climate&#95;in&#95;objective
  - BooleanField
  - unitless
  - If True, then climate costs of CO2 emissions are included in the model's objective function.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;Settings.include&#95;climate&#95;in&#95;objective
* - Settings.include&#95;health&#95;in&#95;objective
  - BooleanField
  - unitless
  - If True, then health costs of NOx, SO2, and PM2.5 emissions are included in the model's objective function.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;Settings.include&#95;health&#95;in&#95;objective
* - Settings.off&#95;grid&#95;flag
  - BooleanField
  - unitless
  - Set to true to enable off&#45;grid analyses, not connected to a bulk power system.
  - false
  - Not declared
  - false
  - false
  - reoptjl/models.py&#58;Settings.off&#95;grid&#95;flag
* - Settings.optimality&#95;tolerance
  - FloatField
  - unknown
  - The threshold for the difference between the solution's objective value and the best possible value at which the solver terminates
  - 0.001
  - maximum&#58; 0.2, minimum&#58; 5e&#45;06
  - 0.001
  - API only&#58; julia&#95;src/http.jl removes this Settings key and passes it to SolverAttributes before calling REoptInputs.
  - reoptjl/models.py&#58;Settings.optimality&#95;tolerance
* - Settings.run&#95;bau
  - BooleanField
  - unitless
  - If True then the Business&#45;As&#45;Usual scenario is also solved to provide additional outputs such as the NPV and BAU costs.
  - true
  - Not declared
  - Settings.off&#95;grid&#95;flag = false&#58; true; Settings.off&#95;grid&#95;flag = true&#58; false
  - API only&#58; julia&#95;src/http.jl removes this Settings key and uses it to select one or two JuMP models before calling REoptInputs.
  - reoptjl/models.py&#58;Settings.run&#95;bau
* - Settings.solver&#95;name
  - TextField
  - unknown
  - Solver used for REopt.jl. Options include HiGHS, Cbc, SCIP, and Xpress
  - "HiGHS"
  - Not declared
  - "HiGHS"
  - "HiGHS"
  - reoptjl/models.py&#58;Settings.solver&#95;name
* - Settings.time&#95;steps&#95;per&#95;hour
  - IntegerField
  - unknown
  - The number of time steps per hour in the REopt model.
  - 1
  - maximum&#58; 2147483647, minimum&#58; &#45;2147483648
  - 1
  - 1
  - reoptjl/models.py&#58;Settings.time&#95;steps&#95;per&#95;hour
* - Settings.timeout&#95;seconds
  - IntegerField
  - unknown
  - The number of seconds allowed before the optimization times out.
  - 600
  - maximum&#58; 1200, minimum&#58; 1
  - 600
  - API only&#58; julia&#95;src/http.jl removes this Settings key and passes it to SolverAttributes before calling REoptInputs.
  - reoptjl/models.py&#58;Settings.timeout&#95;seconds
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
* - Settings.run&#95;bau
  - Grid&#45;connected; flag omitted
  - In the worker payload for Julia
  - true
  - settings&#45;defaults&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Settings.run&#95;bau
  - Off&#45;grid; true supplied but overridden
  - In the worker payload for Julia
  - false
  - settings&#45;off&#45;grid&#45;override&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
* - Settings.run&#95;bau
  - Grid&#45;connected; explicit null
  - In the worker payload for Julia
  - Omitted at this stage
  - settings&#45;null&#45;bau&#45;handoff; reoptjl/models.py&#58;get&#95;input&#95;dict&#95;from&#95;run&#95;uuid
```
