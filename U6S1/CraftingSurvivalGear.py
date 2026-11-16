"""In the aftermath of the zombie apocalypse, your survival depends on crafting essential
gear from limited resources. You are given a list of strings, gear that you can craft 
and a 2D list components where components[i] contains the materials you need to craft gear[i].

Some components are basic supplies that you already have, while others need to be crafted 
from other gear. Additionally, you are given a string array supplies containing all the 
components you initially have in your stash (infinite supply).

Return a list of all the gear you can craft. You can return the list in any order.

UMPIRE:
Understand: 
   Input:
   Gear: a list of strings, representing items ou want to create
   Components:A 2d list where components[i] contaimns a list of strings representing the
   list of items needed to make gear[i]
   Supplies: a list of an infinite number of items

    

   Output:an list of strings for all the gears you can create  
   Edge case: Some gears can't be created, no matter what the ordering is
   -ordering of gears starts from gears that require other gears as a component
 
  
Match: 
-Creating something that requires something else -> toplogical ordering  
-need to keep track of items that we had initially + new items -> set of items
  
   
Plan:
    -create a set of supplies
    -create a dict gear is the key and value is number of components needed to create items
    -create a dict of key is component value is list of gears that need the component 
    -create output list 
    -while set of supplies is mot empty
    -for the given element in supply, retrieve list of gears that needs it from dict
    and decrement by 1 , remove element 
    - if a gear  value is zero in the dict, add the gear to set and to output list
    -return outputList



Implementation: see below

Evaluation:
Time: O(V+E) for every vertices we explore all its edges
Space: O(V+E): store all the vertices and their adjacent nodes with their weights
"""
from collections import defaultdict 
def craftable_gear(gear, components, supplies):
    supp = set(supplies)
    output = []
    gearReq = {}
    compToGear = defaultdict(list)

    for i in range(len(gear)):
        gearReq[gear[i]] = len(components[i])
        for component in components[i]:
            compToGear[component].append(gear[i])
    #print(compToGear)        
    while supp:
        component = supp.pop()
        if component in compToGear:
            for elem in compToGear[component]:
                gearReq[elem] -= 1
                if gearReq[elem] == 0:
                    supp.add(elem)
                    output.append(elem)
                    if len(output) == len(gear):
                        return output

    return output                


    



gear_1 = ["weapon"]
components_1 = [["metal", "wood"]]
supplies_1 = ["metal", "wood", "rope"]

gear_2 = ["weapon", "trap"]
components_2 = [["metal", "wood"], ["weapon", "wire"]]
supplies_2 = ["metal", "wood", "wire"]

gear_3 = ["weapon", "trap", "shelter"]
components_3 = [["metal", "wood"], ["weapon", "wire"], ["trap", "wood", "metal"]]
supplies_3 = ["metal", "wood", "wire"]

gear_4 = ["shelter", "trap", "weapon"]
components_4 = [["trap", "wood", "metal"],["weapon", "wire"], ["metal", "wood"]]
supplies_4= ["metal", "wood", "wire"]

gear_5 = ["weapon", "shelter"]
components_5 = [["metal", "wood"], ["trap", "wood", "metal"]]
supplies_5 = ["metal", "wood", "wire"]

gear_6 = ["weapon", "trap", "shelter"]
components_6 = [["metal", "wood"], ["weapon", "wire"], ["trap", "wood", "metal"]]
supplies_6 = ["metal", "wood", "wire", "silver", "dynamite"]


print(craftable_gear(gear_1, components_1, supplies_1))
print(craftable_gear(gear_2, components_2, supplies_2))
print(craftable_gear(gear_3, components_3, supplies_3))

print(craftable_gear(gear_4, components_4, supplies_4))
print(craftable_gear(gear_5, components_5, supplies_5))
print(craftable_gear(gear_6, components_6, supplies_6))

"""
["weapon"]
Example 1 Explanation: You can craft "weapon" since you have the components "metal" and "wood" in your stash.

["weapon", "trap"]
Example 2 Explanation:
- You can craft "weapon" first since you have "metal" and "wood."
- After crafting "weapon", you can craft "trap" since you have "wire" and the "weapon" you just crafted.

["weapon", "trap", "shelter"]
Example 3 Explanation: 
- You can craft "weapon" first.
- With the "weapon" and "wire", you can craft "trap."
- With the "trap", "wood", and "metal," you can craft "shelter."""