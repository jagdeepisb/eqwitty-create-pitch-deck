# Financial and quantitative integrity

## Construct the model before the chart

Maintain a dated source table of historical actuals by period, currency, entity, reporting basis, accounting policy and audit status. Keep bookings, contracted recurring revenue, recognized revenue, invoicing and cash receipts distinct. Reconcile model history to approved statements; reconcile business-line sums to consolidated totals and explain eliminations. Flag changes in reporting definitions. Do not combine calendar and fiscal periods without explicit mapping.

Build monthly drivers where cash timing matters; aggregate consistently for presentation. Segment revenue by economic unit and channel. Use beginning customers plus acquisition minus churn to derive ending customers; use appropriate average or contract recognition to calculate revenue. Model price, usage, seasonality, expansion, renewal, capacity and discounts. Forecast cost of revenue using delivery drivers (compute, fulfillment, labor, warranty, payment fees, losses), then payroll, operating expenses, capex, taxes, financing and working capital. Match hiring and facilities to real capacity constraints. Distinguish nominal and real currency, and define FX treatment.

## Metric dictionary

| Metric | Definition and controls |
| --- | --- |
| Gross margin | (Recognized revenue minus cost of revenue) / recognized revenue; specify allocation and period; undefined at zero revenue |
| Contribution margin | Net revenue minus explicitly specified incremental costs; define whether acquisition costs are included |
| ARR | Annualized recurring contracted run rate at a date under stated inclusion rules; not recognized revenue |
| NRR | (Opening cohort recurring revenue + expansion - contraction - churn) / opening cohort recurring revenue; exclude new accounts |
| GRR | (Opening cohort recurring revenue - contraction - churn) / opening cohort recurring revenue; exclude expansion |
| CAC | Eligible acquisition expenditure / acquired customers; define attribution window, fully loaded or paid-only costs, and cohort |
| CAC payback | Acquisition cost recovered by cumulative cohort gross contribution; simple CAC/monthly contribution only under stable assumptions |
| LTV | Expected discounted or undiscounted future contribution per customer, with survival, margin and horizon specified; no infinite-horizon shortcut without justification |
| Net burn | Defined cash outflows net of cash inflows excluding specified financing flows; reconcile to cash movement |
| Runway | Cash available divided by steady net burn only when burn is positive and stable; otherwise first projected month below liquidity floor |
| GMV | Value of underlying transactions under a defined cancellation/refund policy; separate from platform revenue |
| Take rate | Defined platform revenue / matching transaction volume, same period and scope |
| Growth | (Current - prior) / prior, same basis; undefined if denominator zero; explain negative bases |
| CAGR | (Ending/beginning)^(1/years) - 1 for positive comparable endpoints and nonzero duration |

Use uncertainty, cohort size and observation window rather than fake precision. Report retention on a consistent time basis. Define active users, paying customers, churn, conversions, pipeline, utilization and qualified leads in context. Do not promote benchmark values as universal targets.

## Forecast and financing reconciliation

Produce base, downside and upside scenarios by changing causal inputs rather than arbitrary revenue multipliers. Test delays, slower conversion, lower price, gross margin compression, churn, hiring, regulatory delay, inventory, working capital, refinancing and FX as material. Distinguish scenario assumptions from commitments. Show monthly cash balances and liquidity floor. Include financing proceeds only in scenarios that explicitly assume financing.

Cash roll-forward: opening cash + operating cash flow + investing cash flow + financing cash flow + applicable FX effect = ending cash. If projecting three statements, balance assets against liabilities plus equity and reconcile cash flow to the balance sheet. Distinguish equity, debt, convertibles, grants and restricted funds. A simplified runway model may omit full statements if disclosed and appropriate.

Ask amount should be linked to a time-bound financing plan: net proceeds after fees, existing available cash, operational spending, capital expenditure, debt repayment, contingency and closing liquidity. Allocation amounts sum to the stated basis; percentages use same denominator. Map each spending category to measurable milestones and dependencies. Identify other financing needed, runway sensitivity and potential dilution when appropriate. Do not invent valuation or terms. If using comparable valuations, align enterprise/equity value, time, geography, growth, margins and multiples; disclose selection bias and limitations.

## Release controls

Check every headline and chart against model cells, every axis unit against source, every growth rate against comparable periods, every total against components, every scenario against its stated assumptions, and every actual/forecast boundary. Recompute rather than eyeball. Avoid presenting adjusted metrics without definition, comparable standard accounting metric and reconciliation where appropriate; legal obligations depend on jurisdiction, issuer and communication. See the SEC reference in the research register for US public-company context, not a universal private-deck rule.
