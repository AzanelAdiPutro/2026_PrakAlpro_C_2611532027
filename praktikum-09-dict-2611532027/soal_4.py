kelas = input().split()
pengumpul = input().split()
pengumpul_set = set(pengumpul)

submitted_set = set(kelas) & pengumpul_set
belum = set(kelas) - pengumpul_set

print("Submitted:", len(submitted_set), "students")
print("Not submitted:", len(belum), "students")

for nomor in kelas:
    if nomor not in pengumpul_set:
        print(nomor)