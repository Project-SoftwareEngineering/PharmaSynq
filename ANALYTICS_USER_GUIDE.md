# Analytics Dashboard - User Guide

## Quick Start

1. **Access the Dashboard**
   - Login to PharmaSynq
   - Click "Analytics" in the navigation menu
   - Wait for data to load (spinner indicates loading)

2. **Navigate the Dashboard**
   - Scroll vertically to view all sections
   - Use date/period selectors to filter data
   - Hover over charts for detailed tooltips
   - Click "Refresh Data" to reload all analytics

---

## Understanding Your Metrics

### 📊 Performance Metrics (Top Row)

#### Today's Revenue
- **What it shows:** Total sales revenue for today
- **Growth Indicator:** 
  - ↗ Green: Higher than yesterday (good!)
  - ↘ Red: Lower than yesterday (needs attention)
- **Use case:** Monitor daily performance, identify exceptional days

#### This Month's Revenue
- **What it shows:** Total sales revenue for current month
- **Growth Indicator:** Compared to last month
- **Use case:** Track monthly targets, compare month-over-month growth

#### Inventory Items
- **What it shows:** Total unique medicines in stock
- **Subtitle:** Number of low stock items (≤10 units)
- **Use case:** Quick inventory health check

#### Expired Items
- **What it shows:** Medicines past expiry date still in stock
- **Color:** Red (alert)
- **Use case:** Identify items to remove from inventory immediately

---

### 💰 Profit Analysis Section

#### Date Range Selection
1. Click "From" date input
2. Select start date from calendar
3. Click "To" date input
4. Select end date from calendar
5. Data automatically refreshes

**Tip:** Use 30-day windows for monthly analysis, 7 days for weekly reviews.

#### Understanding Profit Metrics

**Total Revenue:**
- Sum of all sales (MRP × quantity sold)
- Blue background indicates income

**Total Cost:**
- Sum of purchase costs (cost_price_with_tax × quantity sold)
- Red background indicates expenses

**Total Profit:**
- Revenue minus Cost
- **Green** background = profitable period
- Formula: `Profit = Revenue - Cost`

**Profit Margin:**
- Percentage of revenue that becomes profit
- Formula: `(Profit / Revenue) × 100`
- **Good margins:** 20-40% in pharmacy business
- **Purple** background indicates key KPI

#### Top Profitable Medicines Table

**Columns Explained:**
1. **Medicine:** Name and manufacturer
2. **Units Sold:** Quantity sold in period
3. **Revenue:** Total sales value (MRP-based)
4. **Profit:** Actual profit earned (Revenue - Cost)
5. **Margin:** Profit as % of revenue (badge format)

**How to Use:**
- **Identify Winners:** Top rows are your most profitable products
- **Stock Optimization:** Ensure high-margin items are always in stock
- **Pricing Strategy:** Low-margin items may need price review
- **Vendor Negotiation:** High-volume items with low margin need better purchase prices

**Example Analysis:**
```
Medicine A: ₹10,000 revenue, ₹8,000 profit = 80% margin → EXCELLENT
Medicine B: ₹50,000 revenue, ₹5,000 profit = 10% margin → LOW (review pricing)
```

---

### 📈 Sales Trends Chart

#### Period Selector
- **Daily:** Shows each day's performance (best for recent analysis)
- **Weekly:** Groups sales by week (reduces noise, shows patterns)
- **Monthly:** Month-by-month view (long-term trends)

**When to use each:**
- Daily: Identify peak days, weekend vs weekday patterns
- Weekly: Smooth out daily fluctuations, spot seasonal trends
- Monthly: Year-over-year comparisons, strategic planning

#### Days Selector
- **7 days:** Last week snapshot
- **30 days:** Last month analysis
- **90 days:** Quarterly review
- **180 days:** Half-year trends

#### Reading the Chart

**Blue Area (Revenue):**
- Left Y-axis scale
- Higher peaks = better sales days
- Smooth upward trend = healthy growth
- Sudden drops = investigate causes (stock issues, competition, etc.)

**Green Area (Transactions):**
- Right Y-axis scale
- Number of individual sales
- Compare with revenue: High transactions + low revenue = small-value sales

**Tooltip:**
- Hover over any point to see exact values
- Date/Week/Month identifier
- Revenue amount (formatted as ₹XX,XXX)
- Transaction count
- Average transaction value (daily only)

**Patterns to Look For:**
1. **Consistent Growth:** Smooth upward slope = good
2. **Plateau:** Flat line = market saturation, needs marketing push
3. **Seasonal Spikes:** Recurring patterns (e.g., flu season)
4. **Sudden Drops:** Red flags (competitor, supply issues)
5. **Weekend Patterns:** Lower on weekends? Consider hours/staffing

---

### 💎 Inventory Valuation (Left Card)

#### Key Metrics

**Cost Value:**
- What you paid to acquire current stock
- Your "tied-up capital"
- Formula: `SUM(cost_price_with_tax × quantity_in_stock)`

**MRP Value:**
- What current stock would sell for at full price
- Your "potential revenue"
- Formula: `SUM(mrp × quantity_in_stock)`

**Potential Profit:**
- Expected profit if all inventory sells at MRP
- **Not realized until sold!**
- Formula: `MRP Value - Cost Value`

**Potential Profit Margin:**
- Overall inventory margin
- Target: 25-35% for healthy pharmacy

**Slow Moving Items:**
- No sales in last 30 days
- **Action needed:** Discount, return to wholesaler, or donate before expiry

#### Category Pie Chart

**What it shows:**
- MRP value distribution across categories
- Which categories hold most inventory value

**How to Use:**
1. **Balanced Portfolio:** No single category should dominate (unless specialized)
2. **Seasonal Adjustment:** Flu meds in winter, sunscreens in summer
3. **Space Allocation:** Physical shelf space should match value distribution
4. **Risk Management:** Diversify to reduce expiry losses

**Example:**
```
If 70% value is in "Antibiotics" → High risk if:
- Regulatory changes
- Generic competition
- Single supplier dependency
```

---

### 🛒 Purchase Analysis (Right Card)

#### Summary Metrics

**Total Bills:**
- Number of wholesaler invoices received
- Average: 2-4 bills per week for small pharmacy

**Total Amount:**
- Money spent on purchases
- Compare with revenue to ensure positive cash flow

**Total Quantity:**
- Number of units purchased
- Track inventory growth

**Average Bill Value:**
- Typical purchase order size
- Higher = fewer but larger orders (better discounts?)

#### Top Wholesalers Bar Chart

**What it shows:**
- Spending distribution across vendors
- Longest bar = biggest supplier

**How to Use:**
1. **Vendor Dependency:** 80%+ from one supplier = high risk
2. **Negotiation Power:** High-volume vendors give better terms
3. **Quality Control:** Track defects/returns by vendor
4. **Payment Terms:** Larger purchases may get better credit terms

**Best Practices:**
- Maintain 2-3 primary suppliers (reduce risk)
- Review pricing across vendors quarterly
- Build relationships with top vendors
- Have backup for critical items

---

## Advanced Use Cases

### 1. End-of-Month Review
```
Steps:
1. Set date range: 1st to last day of month
2. Check "This Month" growth vs last month
3. Review top profitable medicines
4. Analyze sales trends (daily view for 30 days)
5. Check slow-moving items
6. Plan next month's purchases
```

### 2. Quarterly Business Review
```
Steps:
1. Set date range: Last 3 months
2. Switch sales trends to "Monthly" view
3. Compare revenue vs cost trends
4. Review category distribution (diversification)
5. Analyze vendor spending patterns
6. Identify underperforming categories
```

### 3. Daily Performance Check
```
Steps:
1. Check "Today's Revenue" card (growth indicator)
2. Compare with "This Month" average daily revenue
3. If behind target: Check inventory alerts, expired items
4. If ahead: Identify what sold well (sales history)
```

### 4. Inventory Optimization
```
Steps:
1. Check "Slow Moving Items" count
2. Review "Expired Items" count
3. View category distribution pie chart
4. Cross-reference with top profitable medicines
5. Decision: Discount slow movers, stock more winners
```

### 5. Vendor Performance Analysis
```
Steps:
1. Review "Top Wholesalers" chart
2. Check "Average Bill Value" for each
3. Cross-reference with "Top Purchased Medicines"
4. Calculate: Cost per unit from each vendor
5. Negotiate better terms with high-volume vendors
```

---

## Troubleshooting

### "No data available"
- **Cause:** No sales/purchases in selected period
- **Solution:** Expand date range, check if database has data

### "Loading forever"
- **Cause:** Backend not running or slow query
- **Solution:** Check backend server, refresh page

### "Charts not rendering"
- **Cause:** Browser compatibility or data format issue
- **Solution:** Use modern browser (Chrome, Firefox, Edge), check console

### "Wrong currency format"
- **Cause:** Locale mismatch
- **Solution:** Currency hardcoded to INR (₹), check if data is in correct units

---

## Tips for Maximum Value

1. **Regular Monitoring:**
   - Check "Today's Revenue" every morning
   - Review weekly trends every Monday
   - Full analysis at month-end

2. **Set Benchmarks:**
   - Note your average daily revenue
   - Track profit margin over time
   - Monitor slow-moving items count

3. **Take Action:**
   - Analytics without action = wasted effort
   - Use insights to make purchasing decisions
   - Adjust pricing based on margins
   - Reduce slow-moving inventory proactively

4. **Compare Periods:**
   - This month vs last month
   - This quarter vs last quarter
   - Same month last year (seasonal comparison)

5. **Export Data:**
   - Use "Export to Excel" for detailed analysis
   - Share PDF reports with stakeholders
   - Archive monthly reports for audits

---

## Common Questions

**Q: Why is profit different from revenue?**
A: Revenue is total sales value. Profit is what remains after subtracting costs. A pharmacy might have ₹1L revenue but only ₹20K profit (20% margin).

**Q: What's a good profit margin?**
A: Pharmacy industry average: 20-35%. Below 15% is concerning, above 40% is excellent.

**Q: Should I focus on high-revenue or high-profit medicines?**
A: High-profit medicines are better for profitability, but high-revenue items drive cash flow. Balance both.

**Q: How often should I check analytics?**
A: Daily quick check (performance cards), weekly trend review, monthly deep dive.

**Q: What does "slow moving" mean?**
A: No sales in 30 days. These tie up capital and risk expiry.

**Q: Can I export data?**
A: Yes! "Export to Excel" and "Export to PDF" buttons (functionality coming soon).

**Q: Why are some categories missing from pie chart?**
A: Only categories with stock appear. Empty categories are excluded.

**Q: How is "growth vs yesterday" calculated?**
A: `((Today's Revenue - Yesterday's Revenue) / Yesterday's Revenue) × 100`

---

## Need Help?

- **Dashboard not loading:** Contact IT support
- **Data looks incorrect:** Verify with sales history
- **Feature requests:** Submit feedback to development team
- **Business insights:** Consult with pharmacy business analyst

---

**Remember:** Analytics are tools to support decisions, not make them for you. Use your business knowledge combined with data insights for best results!
