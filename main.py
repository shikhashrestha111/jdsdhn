# Item unit costs
SMORES_UNIT_COST = 0.50
CHURRO_UNIT_COST = 0.50
FUNFETTI_UNIT_COST = 0.50
total_revenue = 0.00
total_costs=0
# Item selling price
SMORES_PRICE = 3.99
CHURRO_PRICE = 3.99
FUNFETTI_PRICE = 3.99

# Quantities (expected sales)
SMORES_QTY = 300
CHURRO_QTY = 150
FUNFETTI_QTY = 250

#Fees
VENUE_FEE = 700.00
PROCESSING_RATE = 0.030         # 3.0 % 
PROCESSING_FEE = 0.30      # per transaction


smores_revenue = SMORES_QTY * SMORES_PRICE
smores_cost = SMORES_QTY * SMORES_UNIT_COST

churro_revenue = CHURRO_QTY * CHURRO_PRICE
churro_cost = CHURRO_QTY * CHURRO_UNIT_COST

funfetti_revenue = FUNFETTI_QTY * FUNFETTI_PRICE
funfetti_cost = FUNFETTI_QTY * FUNFETTI_UNIT_COST

processing_fees = (PROCESSING_RATE* PROCESSING_RATE) + (smores_revenue* PROCESSING_RATE)

total_cash_in = total_revenue - processing_fees
total_cash_out = total_costs-+ processing_fees
net_profit = total_revenue - total_costs- VENUE_FEE - processing_fees

if net_profit > 0:
   outcome = "PROFIT"
else:
   outcome = "LOSS"

print(f"total revenue: ${total_revenue:,.2f}")
print(f"total costs: ${total_costs:,.2f}")
print(f"processing fees: ${processing_fees:,.2f}")
print(f"venue fee: ${VENUE_FEE:,.2f}")
print(f"Net profit: ${net_profit:,.2f}")

#observations:
# 1. Processing fees grow with total sales and cut into profits.
# 2. Venue fee has a fixed impact; selling more units reduces its effect  per item.
# 3. Items with higher margins (muffins, fruit) help offset smores lower margin.















