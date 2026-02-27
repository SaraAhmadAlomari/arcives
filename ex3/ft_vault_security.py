def vault_security() -> None:
    archived = "archived.txt"
    security_log = "security_log.txt"
    try:
        print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===")
        print("Initiating secure vault access...")
        print("Vault connection established with failsafe protocols\n")
        print("SECURE EXTRACTION:")
        with open(archived, 'r') as vault:
            data = vault.read()
        print(data)
        print("\nSECURE PRESERVATION:")
        with open(security_log, 'w') as vault:
            vault.write("[CLASSIFIED] New security protocols archived\n")
        print("[CLASSIFIED] New security protocols archived")
        print("Vault automatically sealed upon completion")
        print("All vault operations completed with maximum security")
    except FileNotFoundError:
        print(f"ERROR: Vault '{archived}' not found.\n")
    except Exception as e:
        print(f"CRITICAL ERROR: {e}")


if __name__ == "__main__":
    vault_security()
