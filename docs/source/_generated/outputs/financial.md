<!-- GENERATED REFERENCE: DO NOT EDIT -->

**v3 output metadata.** A listed field is not a guarantee that every job returns it.

```{list-table}
:header-rows: 1

* - Field
  - Django type
  - Units
  - Description
  - Source
* - Financial.annualized&#95;payment&#95;to&#95;third&#95;party
  - FloatField
  - unknown
  - The annualized amount the host will pay to the third&#45;party owner over the life of the project.
  - reoptjl/models.py&#58;FinancialOutputs.annualized&#95;payment&#95;to&#95;third&#95;party
* - Financial.breakeven&#95;cost&#95;of&#95;emissions&#95;reduction&#95;per&#95;tonne&#95;CO2
  - FloatField
  - unknown
  - Cost of emissions required to breakeven &#40;NPV = 0&#41; compared to the BAU case LCC.If the cost of health emissions were included in the objective function,calculation of this output value keeps the cost of those emissions at the values input by the user.
  - reoptjl/models.py&#58;FinancialOutputs.breakeven&#95;cost&#95;of&#95;emissions&#95;reduction&#95;per&#95;tonne&#95;CO2
* - Financial.capital&#95;costs&#95;after&#95;non&#95;discounted&#95;incentives
  - FloatField
  - unknown
  - Capital costs for all technologies, including present value of replacement costs and all non&#45;discounted incentives including MACRS.
  - reoptjl/models.py&#58;FinancialOutputs.capital&#95;costs&#95;after&#95;non&#95;discounted&#95;incentives
* - Financial.capital&#95;costs&#95;after&#95;non&#95;discounted&#95;incentives&#95;without&#95;macrs
  - FloatField
  - unknown
  - Capital costs for all technologies, including present value of replacement costs and incentives except for MACRS.
  - reoptjl/models.py&#58;FinancialOutputs.capital&#95;costs&#95;after&#95;non&#95;discounted&#95;incentives&#95;without&#95;macrs
* - Financial.developer&#95;annual&#95;free&#95;cashflows
  - ArrayField
  - unknown
  - Annual free cashflow for the developer in the business&#45;as&#45;usual third party case for all analysis years, including year 0. Future years have not been discounted to account for the time value of money. Only calculated in the third&#45;party case.
  - reoptjl/models.py&#58;FinancialOutputs.developer&#95;annual&#95;free&#95;cashflows
* - Financial.developer&#95;om&#95;and&#95;replacement&#95;present&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Net O&#38;M and replacement costs in present value, after&#45;tax for the third&#45;party developer.Only calculated in the third&#45;party case.
  - reoptjl/models.py&#58;FinancialOutputs.developer&#95;om&#95;and&#95;replacement&#95;present&#95;cost&#95;after&#95;tax
* - Financial.initial&#95;capital&#95;costs
  - FloatField
  - unknown
  - Up&#45;front capital costs for all technologies, in present value, excluding replacement costs and incentives.
  - reoptjl/models.py&#58;FinancialOutputs.initial&#95;capital&#95;costs
* - Financial.initial&#95;capital&#95;costs&#95;after&#95;incentives
  - FloatField
  - unknown
  - Up&#45;front capital costs for all technologies, in present value, excluding replacement costs, including incentives.
  - reoptjl/models.py&#58;FinancialOutputs.initial&#95;capital&#95;costs&#95;after&#95;incentives
* - Financial.initial&#95;capital&#95;costs&#95;after&#95;incentives&#95;bau
  - FloatField
  - unknown
  - Up&#45;front capital costs for BAU technologies such as ExistingBoiler and ExistingChiller, in present value.
  - reoptjl/models.py&#58;FinancialOutputs.initial&#95;capital&#95;costs&#95;after&#95;incentives&#95;bau
* - Financial.internal&#95;rate&#95;of&#95;return
  - FloatField
  - unknown
  - internal Rate of Return of the cost&#45;optimal system. In two&#45;party cases the developer discount rate is used in place of the offtaker discount rate.
  - reoptjl/models.py&#58;FinancialOutputs.internal&#95;rate&#95;of&#95;return
* - Financial.lcc
  - FloatField
  - unknown
  - Optimal lifecycle cost
  - reoptjl/models.py&#58;FinancialOutputs.lcc
* - Financial.lcc&#95;bau
  - FloatField
  - unknown
  - Business as usual lifecycle cost
  - reoptjl/models.py&#58;FinancialOutputs.lcc&#95;bau
* - Financial.lifecycle&#95;MG&#95;upgrade&#95;and&#95;fuel&#95;cost
  - FloatField
  - unknown
  - Component of lifecycle costs &#40;LCC&#41;. This is the cost to upgrade generation and storage technologies to be included in microgridplus present value of microgrid fuel costs.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;MG&#95;upgrade&#95;and&#95;fuel&#95;cost
* - Financial.lifecycle&#95;MG&#95;upgrade&#95;and&#95;fuel&#95;cost&#95;bau
  - FloatField
  - unknown
  - BAU Component of lifecycle costs &#40;LCC&#41;. This is the cost to upgrade generation and storage technologies to be included in microgridplus present value of microgrid fuel costs.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;MG&#95;upgrade&#95;and&#95;fuel&#95;cost&#95;bau
* - Financial.lifecycle&#95;capital&#95;costs
  - FloatField
  - unknown
  - Net capital costs for all technologies, in present value, including replacement costs and incentives.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;capital&#95;costs
* - Financial.lifecycle&#95;capital&#95;costs&#95;bau
  - FloatField
  - unknown
  - Net capital costs for BAU technologies such as ExistingBoiler and ExistingChiller, in present value.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;capital&#95;costs&#95;bau
* - Financial.lifecycle&#95;capital&#95;costs&#95;plus&#95;om&#95;after&#95;tax
  - FloatField
  - unknown
  - Capital cost for all technologies plus present value of operations and maintenance over anlaysis period
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;capital&#95;costs&#95;plus&#95;om&#95;after&#95;tax
* - Financial.lifecycle&#95;chp&#95;standby&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Component of lifecycle costs &#40;LCC&#41;. This value is the present value of all CHP standby charges, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;chp&#95;standby&#95;cost&#95;after&#95;tax
* - Financial.lifecycle&#95;chp&#95;standby&#95;cost&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - BAU Component of lifecycle costs &#40;LCC&#41;. This value is the present value of all CHP standby charges, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;chp&#95;standby&#95;cost&#95;after&#95;tax&#95;bau
* - Financial.lifecycle&#95;elecbill&#95;after&#95;tax
  - FloatField
  - unknown
  - Component of lifecycle costs &#40;LCC&#41;. This value is the present value of all electric utility charges, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;elecbill&#95;after&#95;tax
* - Financial.lifecycle&#95;elecbill&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - BAU Component of lifecycle costs &#40;LCC&#41;. This value is the present value of all electric utility charges, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;elecbill&#95;after&#95;tax&#95;bau
* - Financial.lifecycle&#95;emissions&#95;cost&#95;climate
  - FloatField
  - unknown
  - Total cost of CO2 emissions associated with the site's energy consumption over the analysis period.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;emissions&#95;cost&#95;climate
* - Financial.lifecycle&#95;emissions&#95;cost&#95;climate&#95;bau
  - FloatField
  - unknown
  - Total cost of CO2 emissions associated with the site's energy consumption over the analysis period in the BAU case.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;emissions&#95;cost&#95;climate&#95;bau
* - Financial.lifecycle&#95;emissions&#95;cost&#95;health
  - FloatField
  - unknown
  - Total cost of NOx, SO2, and PM2.5 emissions associated with the site's energy consumption over the analysis period.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;emissions&#95;cost&#95;health
* - Financial.lifecycle&#95;emissions&#95;cost&#95;health&#95;bau
  - FloatField
  - unknown
  - Total cost of NOx, SO2, and PM2.5 emissions associated with the site's energy consumption over the analysis period in the BAU case.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;emissions&#95;cost&#95;health&#95;bau
* - Financial.lifecycle&#95;fuel&#95;costs&#95;after&#95;tax
  - FloatField
  - unknown
  - Component of lifecycle costs &#40;LCC&#41;. This value is the present value of all fuel costs over the analysis period, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;fuel&#95;costs&#95;after&#95;tax
* - Financial.lifecycle&#95;fuel&#95;costs&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Component of lifecycle costs &#40;LCC&#41;. This value is the present value of all fuel costs over the analysis period, after tax in the BAU case.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;fuel&#95;costs&#95;after&#95;tax&#95;bau
* - Financial.lifecycle&#95;generation&#95;tech&#95;capital&#95;costs
  - FloatField
  - unknown
  - Component of lifecycle costs &#40;LCC&#41;. Net capital costs for all generation technologies.Costs are given in present value, including replacement costs and incentives.This value does not include offgrid&#95;other&#95;capital&#95;costs.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;generation&#95;tech&#95;capital&#95;costs
* - Financial.lifecycle&#95;offgrid&#95;other&#95;annual&#95;costs&#95;after&#95;tax
  - FloatField
  - unknown
  - Component of lifecycle costs &#40;LCC&#41;. This value is the present value of offgrid&#95;other&#95;annual&#95;costs over the analysis period, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;offgrid&#95;other&#95;annual&#95;costs&#95;after&#95;tax
* - Financial.lifecycle&#95;offgrid&#95;other&#95;capital&#95;costs
  - FloatField
  - unknown
  - Component of lifecycle costs &#40;LCC&#41;. This value is equal to offgrid&#95;other&#95;capital&#95;costs with straight line depreciation applied over the analysis period. The depreciation expense is assumed to reduce the owner's taxable income.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;offgrid&#95;other&#95;capital&#95;costs
* - Financial.lifecycle&#95;om&#95;costs&#95;after&#95;tax
  - FloatField
  - unknown
  - Component of lifecycle costs &#40;LCC&#41;. This value is the present value of all O&#38;M costs, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;om&#95;costs&#95;after&#95;tax
* - Financial.lifecycle&#95;om&#95;costs&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - BAU Component of lifecycle costs &#40;LCC&#41;. This value is the present value of all O&#38;M costs, after tax in the BAU case.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;om&#95;costs&#95;after&#95;tax&#95;bau
* - Financial.lifecycle&#95;om&#95;costs&#95;before&#95;tax
  - FloatField
  - unknown
  - Life cycle operations and maintenance cost over analysis period before tax.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;om&#95;costs&#95;before&#95;tax
* - Financial.lifecycle&#95;om&#95;costs&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - Business&#45;as&#45;usual present value of operations and maintenance over analysis period
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;om&#95;costs&#95;before&#95;tax&#95;bau
* - Financial.lifecycle&#95;outage&#95;cost
  - FloatField
  - unknown
  - Component of lifecycle costs &#40;LCC&#41;. Expected outage cost.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;outage&#95;cost
* - Financial.lifecycle&#95;outage&#95;cost&#95;bau
  - FloatField
  - unknown
  - BAU Component of lifecycle costs &#40;LCC&#41;. Expected outage cost.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;outage&#95;cost&#95;bau
* - Financial.lifecycle&#95;production&#95;incentive&#95;after&#95;tax
  - FloatField
  - unknown
  - Component of lifecycle costs &#40;LCC&#41;. This value is the present value of all production&#45;based incentives, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;production&#95;incentive&#95;after&#95;tax
* - Financial.lifecycle&#95;production&#95;incentive&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - BAU Component of lifecycle costs &#40;LCC&#41;. This value is the present value of all production&#45;based incentives, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;production&#95;incentive&#95;after&#95;tax&#95;bau
* - Financial.lifecycle&#95;storage&#95;capital&#95;costs
  - FloatField
  - unknown
  - Component of lifecycle costs &#40;LCC&#41;. Net capital costs for all storage technologies.Value is in present value, including replacement costs and incentives.This value does not include offgrid&#95;other&#95;capital&#95;costs.
  - reoptjl/models.py&#58;FinancialOutputs.lifecycle&#95;storage&#95;capital&#95;costs
* - Financial.microgrid&#95;upgrade&#95;cost
  - FloatField
  - unknown
  - Cost to make a distributed energy system islandable from the grid. Determined by multiplying the total capital costs of resultant energy systems from REopt &#40;such as PV and Storage system&#41; with the input value for microgrid&#95;upgrade&#95;cost&#95;fraction &#40;which defaults to 0&#41;.
  - reoptjl/models.py&#58;FinancialOutputs.microgrid&#95;upgrade&#95;cost
* - Financial.net&#95;present&#95;cost
  - FloatField
  - unknown
  - Present value of the total costs incurred by the third&#45;party owning and operating the distributed energy resource assets.
  - reoptjl/models.py&#58;FinancialOutputs.net&#95;present&#95;cost
* - Financial.npv
  - FloatField
  - unknown
  - Net present value of savings realized by the project
  - reoptjl/models.py&#58;FinancialOutputs.npv
* - Financial.offgrid&#95;microgrid&#95;lcoe&#95;dollars&#95;per&#95;kwh
  - FloatField
  - unknown
  - Levelized cost of electricity for modeled off&#45;grid system.
  - reoptjl/models.py&#58;FinancialOutputs.offgrid&#95;microgrid&#95;lcoe&#95;dollars&#95;per&#95;kwh
* - Financial.offtaker&#95;annual&#95;free&#95;cashflows
  - ArrayField
  - unknown
  - Annual free cashflows for the host in the optimal case for all analysis years, including year 0. Future years have not been discounted to account for the time value of money.
  - reoptjl/models.py&#58;FinancialOutputs.offtaker&#95;annual&#95;free&#95;cashflows
* - Financial.offtaker&#95;annual&#95;free&#95;cashflows&#95;bau
  - ArrayField
  - unknown
  - Annual free cashflows for the host in the business&#45;as&#45;usual case for all analysis years, including year 0. Future years have not been discounted to account for the time value of money. Only calculated in the non&#45;third&#45;party case.
  - reoptjl/models.py&#58;FinancialOutputs.offtaker&#95;annual&#95;free&#95;cashflows&#95;bau
* - Financial.offtaker&#95;discounted&#95;annual&#95;free&#95;cashflows
  - ArrayField
  - unknown
  - Annual discounted free cashflows for the host in the optimal case for all analysis years, including year 0. Future years have been discounted to account for the time value of money.
  - reoptjl/models.py&#58;FinancialOutputs.offtaker&#95;discounted&#95;annual&#95;free&#95;cashflows
* - Financial.offtaker&#95;discounted&#95;annual&#95;free&#95;cashflows&#95;bau
  - ArrayField
  - unknown
  - Annual discounted free cashflow for the host in the business&#45;as&#45;usual case for all analysis years, including year 0. Future years have been discounted to account for the time value of money. Only calculated in the non&#45;third&#45;party case.
  - reoptjl/models.py&#58;FinancialOutputs.offtaker&#95;discounted&#95;annual&#95;free&#95;cashflows&#95;bau
* - Financial.om&#95;and&#95;replacement&#95;present&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Net O&#38;M and replacement costs in present value, after&#45;tax.
  - reoptjl/models.py&#58;FinancialOutputs.om&#95;and&#95;replacement&#95;present&#95;cost&#95;after&#95;tax
* - Financial.pwf&#95;e
  - FloatField
  - unknown
  - Present worth factor for electricity costs&#58; the annuity over the analysis period at the electricity cost escalation rate and the offtaker discount rate &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;e
* - Financial.pwf&#95;emissions&#95;cost&#95;CO2&#95;onsite
  - FloatField
  - unknown
  - Present worth factor for the cost of CO2 emissions from onsite fuel burn, accounting for the CO2 cost escalation rate &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;emissions&#95;cost&#95;CO2&#95;onsite
* - Financial.pwf&#95;emissions&#95;cost&#95;NOx&#95;onsite
  - FloatField
  - unknown
  - Present worth factor for the cost of NOx emissions from onsite fuel burn, accounting for the NOx cost escalation rate &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;emissions&#95;cost&#95;NOx&#95;onsite
* - Financial.pwf&#95;emissions&#95;cost&#95;PM25&#95;onsite
  - FloatField
  - unknown
  - Present worth factor for the cost of PM25 emissions from onsite fuel burn, accounting for the PM25 cost escalation rate &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;emissions&#95;cost&#95;PM25&#95;onsite
* - Financial.pwf&#95;emissions&#95;cost&#95;SO2&#95;onsite
  - FloatField
  - unknown
  - Present worth factor for the cost of SO2 emissions from onsite fuel burn, accounting for the SO2 cost escalation rate &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;emissions&#95;cost&#95;SO2&#95;onsite
* - Financial.pwf&#95;fuel&#95;boiler
  - FloatField
  - unknown
  - Present worth factor for Boiler fuel costs&#58; the annuity over the analysis period at the boiler fuel cost escalation rate and the offtaker discount rate. Only if Boiler is modeled &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;fuel&#95;boiler
* - Financial.pwf&#95;fuel&#95;existing&#95;boiler
  - FloatField
  - unknown
  - Present worth factor for ExistingBoiler fuel costs&#58; the annuity over the analysis period at the existing boiler fuel cost escalation rate and the offtaker discount rate. Only if ExistingBoiler is modeled &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;fuel&#95;existing&#95;boiler
* - Financial.pwf&#95;fuel&#95;generator
  - FloatField
  - unknown
  - Present worth factor for Generator fuel costs&#58; the annuity over the analysis period at the generator fuel cost escalation rate and the offtaker discount rate. Only if Generator is modeled &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;fuel&#95;generator
* - Financial.pwf&#95;grid&#95;emissions&#95;CO2
  - FloatField
  - unknown
  - Present worth factor for lifecycle CO2 emissions &#40;lbs&#41; from grid electricity, accounting for the grid emissions factor decrease &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;grid&#95;emissions&#95;CO2
* - Financial.pwf&#95;grid&#95;emissions&#95;NOx
  - FloatField
  - unknown
  - Present worth factor for lifecycle NOx emissions &#40;lbs&#41; from grid electricity, accounting for the grid emissions factor decrease &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;grid&#95;emissions&#95;NOx
* - Financial.pwf&#95;grid&#95;emissions&#95;PM25
  - FloatField
  - unknown
  - Present worth factor for lifecycle PM25 emissions &#40;lbs&#41; from grid electricity, accounting for the grid emissions factor decrease &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;grid&#95;emissions&#95;PM25
* - Financial.pwf&#95;grid&#95;emissions&#95;SO2
  - FloatField
  - unknown
  - Present worth factor for lifecycle SO2 emissions &#40;lbs&#41; from grid electricity, accounting for the grid emissions factor decrease &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;grid&#95;emissions&#95;SO2
* - Financial.pwf&#95;offtaker
  - FloatField
  - unknown
  - Present worth factor over the analysis period at the offtaker discount rate with no escalation &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;offtaker
* - Financial.pwf&#95;om
  - FloatField
  - unknown
  - Present worth factor for O&#38;M costs&#58; the annuity over the analysis period at the O&#38;M cost escalation rate and the owner discount rate &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;om
* - Financial.pwf&#95;owner
  - FloatField
  - unknown
  - Present worth factor over the analysis period at the owner discount rate with no escalation &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.pwf&#95;owner
* - Financial.replacements&#95;future&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Future cost of replacing storage and/or generator systems, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.replacements&#95;future&#95;cost&#95;after&#95;tax
* - Financial.replacements&#95;present&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Present value cost of replacing storage and/or generator systems, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.replacements&#95;present&#95;cost&#95;after&#95;tax
* - Financial.simple&#95;payback&#95;years
  - FloatField
  - unknown
  - Number of years until the cumulative annual cashflows turn positive. If the cashflows become negative again after becoming positive &#40;i.e. due to battery repalcement costs&#41; then simple payback is increased by the number of years that the cash flow is negative beyond the break&#45;even year.
  - reoptjl/models.py&#58;FinancialOutputs.simple&#95;payback&#95;years
* - Financial.third&#95;party&#95;factor
  - FloatField
  - unknown
  - Ratio of the offtaker to the owner after&#45;tax present worth factors with third party ownership, 1.0 otherwise &#91;&#45;&#93;
  - reoptjl/models.py&#58;FinancialOutputs.third&#95;party&#95;factor
* - Financial.year&#95;one&#95;chp&#95;standby&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Year one CHP standby charges, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;chp&#95;standby&#95;cost&#95;after&#95;tax
* - Financial.year&#95;one&#95;chp&#95;standby&#95;cost&#95;before&#95;tax
  - FloatField
  - unknown
  - Year one CHP standby charges, before tax.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;chp&#95;standby&#95;cost&#95;before&#95;tax
* - Financial.year&#95;one&#95;fuel&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Year one fuel cost of all combined fuel&#45;burning techs, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;fuel&#95;cost&#95;after&#95;tax
* - Financial.year&#95;one&#95;fuel&#95;cost&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Year one fuel cost of all combined fuel&#45;burning techs, after tax in the BAU case.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;fuel&#95;cost&#95;after&#95;tax&#95;bau
* - Financial.year&#95;one&#95;fuel&#95;cost&#95;before&#95;tax
  - FloatField
  - unknown
  - Year one fuel cost of all combined fuel&#45;burning techs, before tax.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;fuel&#95;cost&#95;before&#95;tax
* - Financial.year&#95;one&#95;fuel&#95;cost&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - Year one fuel cost of all combined fuel&#45;burning techs, before tax in the BAU case.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;fuel&#95;cost&#95;before&#95;tax&#95;bau
* - Financial.year&#95;one&#95;om&#95;costs&#95;after&#95;tax
  - FloatField
  - unknown
  - Year one operations and maintenance cost after tax.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;om&#95;costs&#95;after&#95;tax
* - Financial.year&#95;one&#95;om&#95;costs&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Year one operations and maintenance cost after tax in the BAU case.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;om&#95;costs&#95;after&#95;tax&#95;bau
* - Financial.year&#95;one&#95;om&#95;costs&#95;before&#95;tax
  - FloatField
  - unknown
  - Year one operations and maintenance cost before tax.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;om&#95;costs&#95;before&#95;tax
* - Financial.year&#95;one&#95;om&#95;costs&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - Year one operations and maintenance cost before tax in the BAU case.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;om&#95;costs&#95;before&#95;tax&#95;bau
* - Financial.year&#95;one&#95;total&#95;operating&#95;cost&#95;after&#95;tax
  - FloatField
  - unknown
  - Year one total operating &#40;electricity, fuel, O&#38;M&#41; costs, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;total&#95;operating&#95;cost&#95;after&#95;tax
* - Financial.year&#95;one&#95;total&#95;operating&#95;cost&#95;after&#95;tax&#95;bau
  - FloatField
  - unknown
  - Year one total operating &#40;electricity, fuel, O&#38;M&#41; costs, after tax in the BAU case.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;total&#95;operating&#95;cost&#95;after&#95;tax&#95;bau
* - Financial.year&#95;one&#95;total&#95;operating&#95;cost&#95;before&#95;tax
  - FloatField
  - unknown
  - Year one total operating &#40;electricity, fuel, O&#38;M&#41; costs, before tax.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;total&#95;operating&#95;cost&#95;before&#95;tax
* - Financial.year&#95;one&#95;total&#95;operating&#95;cost&#95;before&#95;tax&#95;bau
  - FloatField
  - unknown
  - Year one total operating &#40;electricity, fuel, O&#38;M&#41; costs, before tax in the BAU case.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;total&#95;operating&#95;cost&#95;before&#95;tax&#95;bau
* - Financial.year&#95;one&#95;total&#95;operating&#95;cost&#95;savings&#95;after&#95;tax
  - FloatField
  - unknown
  - Year one total operating &#40;electricity, fuel, O&#38;M&#41; cost savings compared to BAU case, after tax.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;total&#95;operating&#95;cost&#95;savings&#95;after&#95;tax
* - Financial.year&#95;one&#95;total&#95;operating&#95;cost&#95;savings&#95;before&#95;tax
  - FloatField
  - unknown
  - Year one total operating &#40;electricity, fuel, O&#38;M&#41; cost savings compared to BAU case, before tax.
  - reoptjl/models.py&#58;FinancialOutputs.year&#95;one&#95;total&#95;operating&#95;cost&#95;savings&#95;before&#95;tax
```

- **Deferred pending verification:** pwf&#95;emissions&#95;cost&#95;CO2&#95;grid. Omit from the generated reference until v3 job results exposure and return conditions are verified.

- **Deferred pending verification:** pwf&#95;emissions&#95;cost&#95;NOx&#95;grid. Omit from the generated reference until v3 job results exposure and return conditions are verified.

- **Deferred pending verification:** pwf&#95;emissions&#95;cost&#95;PM25&#95;grid. Omit from the generated reference until v3 job results exposure and return conditions are verified.

- **Deferred pending verification:** pwf&#95;emissions&#95;cost&#95;SO2&#95;grid. Omit from the generated reference until v3 job results exposure and return conditions are verified.
