# used to define a set of fixed values
# it acts similar to a dictionary, 
# but instead of key and values, we have attribute and its values
# we use enums when we have a fixed data and want a convenient way of accessing it

from enum import Enum

class TrafficLight(Enum):
    Green = 1
    Yellow = 2
    Red = 3
    
    def next_light(current_light):
        if current_light == TrafficLight.Red:
            return TrafficLight.Green
        elif current_light == TrafficLight.Green:
            return TrafficLight.Yellow
        elif current_light == TrafficLight.Yellow:
            return TrafficLight.Red
    
red = TrafficLight(3)
green = TrafficLight(1)
print(red, red.name, red.value)
print(TrafficLight.next_light(green))