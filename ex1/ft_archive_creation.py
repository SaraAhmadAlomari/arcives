def archive_creation() -> None:
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    try:
        filename = "new_discovery.txt"
        print(f"Initializing new storage unit: {filename}")
        fd = open(filename, 'w')
        fd.write("[ENTRY 001]New quantum algorithm discovered\n")
        fd.write("[ENTRY 002]Efficiency increased by 347%\n")
        fd.write("[ENTRY 003]Archived by Data Archivist sarah alomari\n")
        fd.close()
        print("Storage unit created successfully...\n")
        print("Data inscription complete. Storage unit sealed.")
        print(f"Archive {filename} ready for long-term preservation.")
    except Exception as e:
        print(f"ERROR:An error ocurred: {e}")


if __name__ == "__main__":
    archive_creation()
