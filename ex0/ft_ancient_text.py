def ancient_text() -> None:
    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    filename = "ancient_fragment.txt"
    try:
        fd = open(filename, "r")
        contant = fd.read()
        print(f"Accessing Storage Vault: {filename}")
        print("Connection established...")
        print("\nRECOVERED DATA:")
        print(contant)
        fd.close()
        print("\nData recovery complete. Storage unit disconnected.")
    except FileNotFoundError as e:
        print(f"ERROR:Storage vault not found: {e}")


if __name__ == "__main__":
    ancient_text()
