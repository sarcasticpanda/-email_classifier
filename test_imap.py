import imaplib
import sys

print("=" * 60)
print("Gmail IMAP Connection Test")
print("=" * 60)

email = input("\nEnter your Gmail address: ")
password = input("Enter your App Password (16 chars, no spaces): ")

print("\nTesting connection to imap.gmail.com...")

try:
    # Connect to Gmail IMAP
    mail = imaplib.IMAP4_SSL("imap.gmail.com")
    print("✓ Connected to Gmail IMAP server")
    
    # Try to login
    mail.login(email, password)
    print("✓ Login successful!")
    
    # Select inbox
    mail.select("inbox")
    print("✓ Inbox selected")
    
    # Get email count
    status, messages = mail.search(None, "ALL")
    email_count = len(messages[0].split())
    print(f"✓ Found {email_count} emails in inbox")
    
    mail.close()
    mail.logout()
    
    print("\n" + "=" * 60)
    print("SUCCESS! Your Gmail IMAP is configured correctly!")
    print("=" * 60)
    print("\nYou can now use these credentials in the app.")
    
except imaplib.IMAP4.error as e:
    print(f"\n✗ IMAP Error: {e}")
    print("\n" + "=" * 60)
    print("COMMON ISSUES:")
    print("=" * 60)
    print("1. Make sure IMAP is enabled in Gmail:")
    print("   - Go to Gmail Settings → See all settings")
    print("   - Go to 'Forwarding and POP/IMAP' tab")
    print("   - Enable IMAP and Save")
    print("\n2. Use an App Password (NOT your regular password):")
    print("   - Go to: https://myaccount.google.com/apppasswords")
    print("   - Sign in to your Google account")
    print("   - Click 'Create' and give it a name")
    print("   - Copy the 16-character password")
    print("   - Use that password (no spaces)")
    print("\n3. If App Passwords option is not available:")
    print("   - You need to enable 2-Step Verification first")
    print("   - Go to: https://myaccount.google.com/security")
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    print("\nPlease check your credentials and try again.")

print("\n")
