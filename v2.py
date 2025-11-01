import pywhatkit
import datetime
import time

# Receiver phone number (with country code)
phone_number = "+917350629125"

# Your messages
msg1 = "🌞 Good Morning! This is your first automated message of the day."
msg2 = "🌆 Evening reminder — have a great day ahead!"

# Time settings (24-hour format)
first_msg_time = (10, 17)   # 9:00 AM
second_msg_time = (22, 18) # 9:00 PM

def wait_until(target_hour, target_minute):
    """Pauses execution until the given time."""
    while True:
        now = datetime.datetime.now()
        if now.hour == target_hour and now.minute == target_minute:
            break
        time.sleep(20)  # check every 20 seconds

def send_message(phone, message):
    """Sends message instantly using WhatsApp Web."""
    try:
        print(f"Opening WhatsApp Web to send: {message}")
        pywhatkit.sendwhatmsg_instantly(
            phone_no=phone,
            message=message,
            wait_time=20,
            tab_close=True,
            close_time=5
        )
        print("✅ Message sent successfully!")
    except Exception as e:
        print("❌ Error:", e)

while True:
    now = datetime.datetime.now()
    if now.hour == first_msg_time[0] and now.minute == first_msg_time[1]:
        send_message(phone_number, msg1)
        time.sleep(60)  # prevent duplicate sending

    if now.hour == second_msg_time[0] and now.minute == second_msg_time[1]:
        send_message(phone_number, msg2)
        time.sleep(60)

    time.sleep(20)  # check every 20 seconds
