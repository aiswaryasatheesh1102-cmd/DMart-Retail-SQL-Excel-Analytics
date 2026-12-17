# Data dictionary
Synthetic generated data; INR; dates ISO 8601. Sales lines are bulk observations, not customer transactions.

## stores
| Field | SQLite type |
|---|---|
| store_id | INTEGER |
| city | TEXT |
| sqft | INTEGER |

## products
| Field | SQLite type |
|---|---|
| sku_id | INTEGER |
| category | TEXT |
| product | TEXT |
| mrp | REAL |
| unit_cost | REAL |

## calendar
| Field | SQLite type |
|---|---|
| date | TEXT |
| month | TEXT |
| fiscal_year | TEXT |

## sales
| Field | SQLite type |
|---|---|
| line_id | INTEGER |
| date | TEXT |
| store_id | INTEGER |
| sku_id | INTEGER |
| units | INTEGER |
| discount | REAL |
| selling_price | REAL |
| revenue | REAL |
| cogs | REAL |

## inventory
| Field | SQLite type |
|---|---|
| store_id | INTEGER |
| sku_id | INTEGER |
| date | TEXT |
| opening | INTEGER |
| received | INTEGER |
| sold | INTEGER |
| shrink | INTEGER |
| closing | INTEGER |
| unmet_demand | INTEGER |
| shrink_cost | REAL |

## expenses
| Field | SQLite type |
|---|---|
| store_id | INTEGER |
| date | TEXT |
| rent | REAL |
| payroll | REAL |
| utilities | REAL |
| other | REAL |

## Relationships
stores → sales, inventory, expenses; products → sales, inventory; calendar → all facts. All one-to-many.

## KPIs
Revenue = sum discounted sales; COGS = units × unit cost; gross profit = revenue − COGS; modeled operating profit = gross profit − shrink cost − expenses; margin = profit / revenue; unmet demand = modeled demand − units sold.