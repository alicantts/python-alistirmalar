matematik_dersi = {"Ali", "Veli", "Mehmet", "Ahmet"}
fizik_dersi = {"Serkan", "Ali", "Ahmet", "Enes"}

print(f"Derslerdeki ortak ogrenciler: {matematik_dersi & fizik_dersi}")
print(f"Sadece matematik dersindeki ogrenciler: {matematik_dersi - fizik_dersi}")
print(f"Sadece fizik dersindeki ogrenciler: {fizik_dersi - matematik_dersi}")
