import os

from organizer import organize_folder

print("=" * 60)
print("      AUTOMATED FILE ORGANIZER v2.0")
print("=" * 60)

folder_path = input("\nEnter folder path: ").strip()

if os.path.exists(folder_path):

    summary, total = organize_folder(folder_path)

    print("\n" + "=" * 50)
    print("        ORGANIZATION SUMMARY")
    print("=" * 60)

    for category, count in summary.items():
        print(f"{category:<15} : {count}")

    print("-" * 50)
    print(f"Total Files Organized : {total}")

else:
    print("\nFolder does not exist.")

print("\nOrganization completed successfully!")