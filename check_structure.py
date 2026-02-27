import os

print("=" * 50)
print("📂 CURRENT DIRECTORY:")
print(os.getcwd())
print("=" * 50)

print("\n📁 FILES IN CURRENT DIRECTORY:")
for item in os.listdir('.'):
    print(f"  {'📁' if os.path.isdir(item) else '📄'} {item}")

print("\n" + "=" * 50)
print("🔍 LOOKING FOR KEY FILES:")
print("=" * 50)

files_to_find = ['manage.py', 'db.sqlite3', 'simulate_device.py']
folders_to_find = ['iot_platform', 'dashboard']

for file in files_to_find:
    if os.path.exists(file):
        print(f"  ✅ {file} - FOUND")
    else:
        print(f"  ❌ {file} - NOT FOUND")

for folder in folders_to_find:
    if os.path.isdir(folder):
        print(f"  ✅ {folder}/ - FOUND")
    else:
        print(f"  ❌ {folder}/ - NOT FOUND")

print("\n" + "=" * 50)
print("📍 FULL PATH:")
print("=" * 50)
print(os.path.abspath('.'))
