n = int(input())
kas = {}
urutan = []

for _ in range(n):
    nama, nominal = input().split()
    nominal = int(nominal)

    if nama not in kas:
        kas[nama] = 0
        urutan.append(nama)

    kas[nama] += nominal

for nama in urutan:
    print(f"{nama}: {kas[nama]}")

total_cash = sum(kas.values())

top_name = urutan[0]
for nama in urutan:
    if kas[nama] > kas[top_name]:
        top_name = nama

print("Total cash:", total_cash)
print(f"Top contributor: {top_name} ({kas[top_name]})")