>>> import pandas as pd
>>> import numpy as np
>>> import matplotlib.pyplot as plt
>>>
>>>
>>>
shipments)]:
...     df.to_csv(f"{name}.csv", index=False)
...
... dupes = orders[orders.duplicated(subset=["order_id"], keep=False)].assign(rea\
son="Duplicate order_id")
... orders_clean = orders.drop_duplicates(subset=["order_id"], keep="first")
...
... merged = (
...     orders_clean
...     .merge(shipments, on="order_id", how="left", validate="1:1")
...     .merge(inventory, on="sku", how="left", suffixes=("_ord", "_inv"), valida\
te="m:1")
... )
... assert len(merged) == len(orders_clean), f"Row explosion: {len(orders_clean)}\
 -> {len(merged)}"
...
... missing_dates = merged[merged["ship_date"].isna()][["order_id", "sku", "order\
_qty", "unit_ord"]].rename(columns={"unit_ord": "unit"}).assign(reason="Missing s\
hip_date")
... unit_mismatch = merged[merged["unit_ord"] != merged["unit_inv"]][["order_id",\
 "sku", "order_qty", "unit_ord"]].rename(columns={"unit_ord": "unit"}).assign(rea\
son="Unit mismatch")
...
... exceptions_df = pd.concat([dupes[["order_id", "sku", "order_qty", "unit", "re\
ason"]], missing_dates, unit_mismatch], ignore_index=True)
... exceptions_df.to_csv("exceptions.csv", index=False)
...
... inventory["dos_base"] = (inventory["on_hand_qty"] / inventory["daily_demand"]\
).round(1)
... inventory["dos_stress"] = (inventory["on_hand_qty"] / (inventory["daily_deman\
d"] * 1.2)).round(1)
... inventory["at_risk_5d"] = inventory["dos_stress"] < 5
...
... print(exceptions_df["reason"].value_counts().to_string())
... print()
... print(inventory[["sku", "on_hand_qty", "dos_base", "dos_stress", "at_risk_5d"\
]].to_string(index=False))
...
... plt.figure(figsize=(8, 4))
... exceptions_df["reason"].value_counts().plot(kind="barh")
... plt.title("ERP Reconciliation Exceptions")
... plt.xlabel("Flagged Rows")
... plt.tight_layout()
... plt.savefig("chart.png", dpi=150)
...
reason
Duplicate order_id    4
Missing ship_date     2
Unit mismatch         1

  sku  on_hand_qty  dos_base  dos_stress  at_risk_5d
SKU-A          120      10.0         8.3       False
SKU-B           45       5.6         4.7        True
SKU-C           15       2.5         2.1        True
SKU-D           90       9.0         7.5       False
SKU-E           60       8.6         7.1       False