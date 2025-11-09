# Analytics Dashboard - Visual Layout Guide

## Page Structure

```
╔════════════════════════════════════════════════════════════════════════╗
║  ADVANCED ANALYTICS                                    [Refresh Data]  ║
║  Comprehensive business insights and performance metrics               ║
╠════════════════════════════════════════════════════════════════════════╣
║                                                                        ║
║  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ║
║  │ 💰 Today's   │ │ 📊 This      │ │ 📦 Inventory │ │ ⏰ Expired   │ ║
║  │    Revenue   │ │    Month     │ │    Items     │ │    Items     │ ║
║  │  ₹XX,XXX     │ │  ₹XXX,XXX    │ │    XXX       │ │    X         │ ║
║  │  ↗ +X.X%     │ │  ↗ +XX.X%    │ │  X low stock │ │ Needs attn   │ ║
║  └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘ ║
║                                                                        ║
╠════════════════════════════════════════════════════════════════════════╣
║  📈 PROFIT ANALYSIS                    [From: ____] [To: ____]        ║
╠════════════════════════════════════════════════════════════════════════╣
║  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐    ║
║  │Total Revenue│ │ Total Cost  │ │Total Profit │ │Profit Margin│    ║
║  │ ₹XXX,XXX    │ │ ₹XXX,XXX    │ │ ₹XX,XXX     │ │  XX.XX%     │    ║
║  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘    ║
║                                                                        ║
║  Top Profitable Medicines                                              ║
║  ┌────────────────────────────────────────────────────────────────┐   ║
║  │Medicine        │Units│Revenue  │Profit   │Margin              │   ║
║  ├────────────────────────────────────────────────────────────────┤   ║
║  │Paracetamol 500 │ 150 │₹15,000  │₹5,000   │[33.3%]            │   ║
║  │Amoxicillin 250 │ 120 │₹24,000  │₹8,000   │[33.3%]            │   ║
║  │Ibuprofen 400   │ 100 │₹12,000  │₹4,000   │[33.3%]            │   ║
║  │...             │ ... │...      │...      │...                 │   ║
║  └────────────────────────────────────────────────────────────────┘   ║
╠════════════════════════════════════════════════════════════════════════╣
║  📉 SALES TRENDS          [Period: Daily ▼] [Days: 30 ▼]              ║
╠════════════════════════════════════════════════════════════════════════╣
║                      Area Chart with Gradients                         ║
║  Revenue ↑                                                             ║
║  ₹XX,XXX│     ╱╲                    ╱╲                                ║
║  ₹XX,XXX│    ╱  ╲      ╱╲          ╱  ╲         Transactions          ║
║  ₹XX,XXX│   ╱    ╲    ╱  ╲    ╱╲  ╱    ╲   ╱╲    (right axis) ↑      ║
║  ₹XX,XXX│  ╱      ╲  ╱    ╲  ╱  ╲╱      ╲ ╱  ╲                        ║
║  ₹XX,XXX│ ╱        ╲╱      ╲╱            ╲     ╲                       ║
║  ───────┴──────────────────────────────────────────────────→ Date     ║
║          [Blue: Revenue]  [Green: Transactions]                        ║
╠════════════════════════════════════════════════════════════════════════╣
║  LEFT COLUMN (50%)          │  RIGHT COLUMN (50%)                      ║
╠═════════════════════════════╪══════════════════════════════════════════╣
║  💎 INVENTORY VALUATION     │  🛒 PURCHASE ANALYSIS (30 Days)         ║
║  ┌─────────────────────┐    │  ┌──────┐ ┌──────┐ ┌──────┐ ┌──────┐   ║
║  │ Cost Value          │    │  │Bills │ │Amount│ │Qty   │ │Avg   │   ║
║  │ ₹XXX,XXX            │    │  │  XX  │ │₹XX,XX│ │ XXX  │ │₹X,XXX│   ║
║  ├─────────────────────┤    │  └──────┘ └──────┘ └──────┘ └──────┘   ║
║  │ MRP Value           │    │                                          ║
║  │ ₹XXX,XXX            │    │  Top Wholesalers (Bar Chart)            ║
║  ├─────────────────────┤    │  Wholesaler 1  ████████████ ₹XX,XXX     ║
║  │ Potential Profit    │    │  Wholesaler 2  ████████ ₹XX,XXX         ║
║  │ ₹XX,XXX             │    │  Wholesaler 3  ██████ ₹XX,XXX           ║
║  ├─────────────────────┤    │  Wholesaler 4  ████ ₹X,XXX              ║
║  │ Slow Moving Items   │    │  Wholesaler 5  ███ ₹X,XXX               ║
║  │ XX                  │    │                                          ║
║  └─────────────────────┘    │                                          ║
║                             │                                          ║
║  Value by Category          │                                          ║
║       (Pie Chart)           │                                          ║
║         ╱─────╲             │                                          ║
║        ╱   │   ╲            │                                          ║
║       │ ───┼─── │           │                                          ║
║        ╲   │   ╱            │                                          ║
║         ╲─────╱             │                                          ║
║   [Multiple colors]         │                                          ║
╠═════════════════════════════╧══════════════════════════════════════════╣
║  📄 EXPORT REPORTS                                                     ║
║  Download comprehensive analytics reports                              ║
║                                   [📊 Export to Excel] [📄 Export PDF] ║
╚════════════════════════════════════════════════════════════════════════╝
```

## Color Coding

### Metric Cards:
- **Green** (Today's Revenue): Success/Growth
- **Blue** (This Month): Primary/Information
- **Purple** (Inventory Items): Neutral/Inventory
- **Red** (Expired Items): Alert/Warning

### Profit Analysis Boxes:
- **Blue** background: Total Revenue
- **Red** background: Total Cost
- **Green** background: Total Profit
- **Purple** background: Profit Margin

### Charts:
- **Area Chart**: Blue (Revenue) + Green (Transactions) with gradients
- **Pie Chart**: Dynamic colors from COLORS palette
- **Bar Chart**: Indigo horizontal bars

## Interactive Elements

1. **Date Range Inputs**: HTML5 date pickers for custom periods
2. **Period Dropdown**: Daily/Weekly/Monthly selector
3. **Days Dropdown**: 7/30/90/180 days selector
4. **Refresh Button**: Blue button to reload all data
5. **Export Buttons**: Green (Excel) and Red (PDF)
6. **Hover Effects**: Cards lift, tooltips appear, rows highlight
7. **Table Sorting**: Click headers to sort (future)

## Responsive Behavior

### Desktop (>1024px):
- 4 metric cards in a row
- 2-column layout for Inventory/Purchase
- Full-width charts
- 10 rows in top medicines table

### Tablet (768px-1023px):
- 2 metric cards per row (2 rows)
- 2-column layout maintained
- Charts responsive to container

### Mobile (<768px):
- 1 metric card per row (4 rows)
- Single column layout
- Horizontal scroll on tables
- Charts adapt to width

## Data Refresh Flow

```
User clicks "Refresh Data"
          ↓
Loading spinner appears
          ↓
Promise.all([5 API calls in parallel])
          ↓
┌─────────────────────┐
│ 1. Profit Analysis  │
│ 2. Sales Trends     │
│ 3. Inventory Value  │
│ 4. Purchase Data    │
│ 5. Performance KPIs │
└─────────────────────┘
          ↓
Data stored in React state
          ↓
Charts re-render
          ↓
Loading spinner disappears
          ↓
User sees updated analytics
```

## Value Formatting Examples

- **Currency**: ₹12,345 (Indian Rupee with comma separators)
- **Numbers**: 1,234 (comma-separated thousands)
- **Percentages**: 25.43% (2 decimal places)
- **Dates**: 2024-01-15 (YYYY-MM-DD)
- **Weeks**: 2024-W03 (ISO week format)
- **Months**: 2024-01 (YYYY-MM)

## Performance Considerations

- **Parallel Loading**: All 5 endpoints called simultaneously
- **Memoization**: React state prevents unnecessary re-renders
- **Lazy Loading**: Charts only render when data available
- **Debouncing**: Date changes don't trigger instant reload (useEffect dependency)
- **Responsive Charts**: SVG scales smoothly without pixelation

## Accessibility Features

- **Semantic HTML**: Proper heading hierarchy
- **ARIA Labels**: Screen reader support
- **Keyboard Navigation**: Tab through interactive elements
- **Color Contrast**: WCAG AA compliant
- **Focus States**: Visible focus indicators

---

This visual guide helps developers and stakeholders understand the layout and functionality without running the application.
