
#continuesly monitor temperature and provide status and suggestions
 import time
 import random
def battery_temperature_SS(temp):
    if temp <=35:
        status ="cool"
        suggestion ="battery temperature is safe.continue driving."

    elif temp <=45:
        status ="Moderate"
        suggestion =" temperature is normal. Drive carefully."

    elif temp <=55:
        status ="high"
        suggestion ="battery is heating up.reduce speed."

    elif temp <=65:
        status="risky"
        suggestion="stop the car soon and let battery cool."
    else:
        status="critical"
        suggestion="STOP IMMEDIATELY! battery overheating."

        return status,suggestion
    
    temperature =40 #intial temperarure
    while True:
        temperature += random.uniform(-1,3) #simulate temperature changes

        status,suggestion =battery_temperature_SS(temperature)
        
        print(f"Temp:{temperature:.1f} C| Staus:{status}| Suggestion:{suggestion}")
        time.sleep(3) #wait for 3 seconds
 