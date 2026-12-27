# Hospitality Revenue Management Insights

This independent case study uses synthetic data. Results illustrate analytical methods and do not represent verified business outcomes.


[Dashboard](Hotels.html) · [Excel model](Hotels.xlsx) · [DAX](Hotels.dax) · [Monthly data](Hotels.csv) · [Bookings](Bookings.csv) · [Transactions](Transactions.csv)

AtliQ Grands scenario, May to July 2025. Each of 34,230 bookings covers one room-night. BookingID links a status to one settlement, including zero revenue on cancellations. The model assigns 35 available rooms per city and channel per day. This fixed allocation is a simplifying assumption.

- Occupancy was 77.27% (29,856 occupied nights / 38,640 available nights). Realization was 87.22% (occupied / booked). Gross room revenue per occupied night was INR 6,295.37 (ADR). Revenue per available night was INR 4,864.25 (RevPAR).
- Online agencies delivered 9,038 stays from 11,573 bookings and charged INR 10.25 million in commissions. Test direct rebooking offers and compare net revenue after acquisition costs. Commissions alone do not prove avoidable losses.
- Net revenue deducts commissions. The dataset excludes competitor supply and sales, so it cannot measure a 20% market share recovery.

## Explore the dashboard

Download the ZIP from the Code menu, extract it and open Hotels.html in a browser. Use the filters to change the selection and choose a metric to update both charts. In Hotels.xlsx, filter Records to change the visible total on Overview. The monthly chart retains the full series.

## Power BI setup

Import Hotels.csv as Hotels. Keep Month and categorical dimensions as text. Set numeric measures to whole numbers. Create each measure separately from Hotels.dax. Format ratios as percentages and monetary values as INR. Compare cards with the Excel overview. This project supplies calculation source and an offline HTML dashboard. No PBIX is included. Power BI Desktop execution remains unverified.

| Page | Slicers | Trend | Comparison |
|---|---|---|---|
| Hotels | Month, City, Channel | RevPAR by Month | Net revenue by Channel |

## Rebuild and test


Python 3.12 and Node.js 20 or newer. Run from the extracted directory. The builder reads the included source CSV files and regenerates the analysis table, workbook, DAX and dashboard.

```sh
python -m pip install -r requirements.txt
python build.py
python verify.py
node test.js
```

