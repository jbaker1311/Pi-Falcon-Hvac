import can

# Define IDs from your spreadsheet
HVAC_ID = 0x353 # 851 in Decimal
BODY_ID = 0x403 # 1027 in Decimal

bus = can.interface.Bus(channel='can0', bustype='socketcan')

print(f"Listening for HVAC (851) and Body (1027) messages...")

try:
    while True:
        msg = bus.recv()
        
        # Decode HVAC Data
        if msg.arbitration_id == HVAC_ID:
            data = msg.data
            temp = data[3] / 2
            fan_speed = data[7] & 0x0F # Get lower 4 bits
            ac_on = not (data[0] & 128)
            print(f"[HVAC] Temp: {temp}C | Fan: {fan_speed} | AC: {'ON' if ac_on else 'OFF'}")
            
        # Decode Body Data (Doors/Locks)
        elif msg.arbitration_id == BODY_ID:
            data = msg.data
            unlocked = (data[6] == 1) # Example based on your X7=1
            print(f"[BODY] Unlocked: {unlocked}")

except KeyboardInterrupt:
    print("Stopping sniffer...")
