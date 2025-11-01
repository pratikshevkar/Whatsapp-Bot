# Import required module
import pywhatkit

# Step 1: Set receiver phone number (must include country code, no spaces)
phone_number = "+917350629125"  # Example: +91 for India

# Step 2: Message to send
message = "Hey 👋 this is an automated WhatsApp message sent instantly using Python!"

# Step 3: Send the message instantly
# wait_time = seconds to wait before sending after WhatsApp Web opens
# tab_close = whether to close the tab automatically after sending
# close_time = seconds to wait before closing the tab
try:
    print("Opening WhatsApp Web... please wait ⏳")
    pywhatkit.sendwhatmsg_instantly(
        phone_no=phone_number,
        message=message,
        wait_time=20,   # Adjust if your internet is slow (20–30 sec recommended)
        tab_close=True,
        close_time=5
    )
    print("✅ Message sent successfully!")

except Exception as e:
    print("❌ An error occurred:", e)
