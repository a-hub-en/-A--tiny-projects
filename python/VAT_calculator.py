net = float(input("Net price: "))

vat = 0.2
vat_value = net + net * vat

print(f"Gross: £{vat_value:.2f}")