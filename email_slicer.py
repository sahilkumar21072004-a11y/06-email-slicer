print("📧 EMAIL SLICER TOOL\n")

email = input("Enter your email address: ").strip()

# Validate email
if "@" not in email or "." not in email:
    print("❌ Invalid email address")
else:
    username, domain = email.split("@")
    domain_name, extension = domain.split(".")

    print("\n✅ Email Sliced Successfully!")
    print(f"👤 Username       : {username}")
    print(f"🌐 Domain Name    : {domain_name}")
    print(f"📎 Domain Extension: .{extension}")
