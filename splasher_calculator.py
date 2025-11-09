#!/usr/bin/python3
# Python 3.13.7 - A calculator for magic splashing in Old School Runescape

#imports
from tabulate import tabulate
import requests
from math import ceil

# initializing variables
curr_exp = 0
curr_lvl = 0
targ_lvl = 0
valid_spells = []

# tables
exp_table = {
    1: 0, 2: 83, 3: 174, 4: 276, 5: 388, 6: 512, 7: 650, 8: 801, 9: 969, 10: 1154,
    11: 1358, 12: 1584, 13: 1833, 14: 2107, 15: 2411, 16: 2746, 17: 3115, 18: 3523, 19: 3973, 20: 4470,
    21: 5018, 22: 5624, 23: 6291, 24: 7028, 25: 7842, 26: 8740, 27: 9730, 28: 10824, 29: 12031, 30: 13363,
    31: 14833, 32: 16456, 33: 18247, 34: 20224, 35: 22406, 36: 24815, 37: 27473, 38: 30408, 39: 33648, 40: 37224,
    41: 41171, 42: 45529, 43: 50339, 44: 55649, 45: 61512, 46: 67983, 47: 75127, 48: 83014, 49: 91721, 50: 101333,
    51: 111945, 52: 123660, 53: 136594, 54: 150872, 55: 166636, 56: 184040, 57: 203254, 58: 224466, 59: 247886, 60: 273742,
    61: 302288, 62: 333804, 63: 368599, 64: 407015, 65: 449428, 66: 496254, 67: 547953, 68: 605032, 69: 668051, 70: 737627,
    71: 814445, 72: 899257, 73: 992895, 74: 1096278, 75: 1210421, 76: 1336443, 77: 1475581, 78: 1629200, 79: 1798808, 80: 1986068,
    81: 2192818, 82: 2421087, 83: 2673114, 84: 2951373, 85: 3258594, 86: 3597792, 87: 3972294, 88: 4385776, 89: 4842295, 90: 5346332,
    91: 5902831, 92: 6517253, 93: 7195629, 94: 7944614, 95: 8771558, 96: 9684577, 97: 10692629, 98: 11805606, 99: 13034431
}
inv_exp_table = {v:k for k, v in exp_table.items()}

spell_table = [["Wind Strike", 1, 5.5, 0, 0, 0],
               ["Water Strike", 5, 7.5, 0, 0, 0],
               ["Earth Strike", 9, 9.5, 0, 0, 0],
               ["Fire Strike", 13, 11.5, 0, 0, 0],
               ["Wind Bolt", 17, 13.5, 0, 0, 0],
               ["Water Bolt", 23, 16.5, 0, 0, 0],
               ["Earth Bolt", 29, 19.5, 0, 0, 0],
               ["Fire Bolt", 35, 22.5, 0, 0, 0],
               ["Wind Blast", 41, 25.5, 0, 0, 0],
               ["Water Blast", 47, 28.5, 0, 0, 0],
               ["Earth Blast", 53, 31.5, 0, 0, 0],
               ["Fire Blast", 59, 34.5, 0, 0, 0]]

runes_id_table = {
    "Air rune": 556,
    "Water rune": 555,
    "Earth rune": 557,
    "Fire rune": 554,
    "Mind rune": 558,
    "Chaos rune": 562,
    "Death rune": 560
}
inv_runes_id_table = {v:k for k, v in runes_id_table.items()}

runes_prices = {}

runes_for_spell = [ # Name, Air runes, Water runes, Earth runes, Fire runes
    ["Wind Strike", 1, 0, 0, 0],
    ["Water Strike", 1, 1, 0, 0],
    ["Earth Strike", 1, 0, 2, 0],
    ["Fire Strike", 2, 0, 0, 3],
    ["Wind Bolt", 2, 0, 0, 0],
    ["Water Bolt", 2, 2, 0, 0],
    ["Earth Bolt", 2, 0, 3, 0],
    ["Fire Bolt", 3, 0, 0, 4],
    ["Wind Blast", 3, 0, 0, 0],
    ["Water Blast", 3, 3, 0, 0],
    ["Earth Blast", 3, 0, 4, 0],
    ["Fire Blast", 4, 0, 0, 5]
]

# Setup API
contact = input("Please enter a contact (email or Discord) so the API authors don't kill me:\n> ")

url = "https://prices.runescape.wiki/api/v1/osrs/latest"
headers = {
    'User-Agent': 'Rune price checker for splashing calculator',
    'From': contact
}
response = requests.get(url, headers=headers)
data = response.json()
if response.status_code == 200:
    for k, v in runes_id_table.items():
        runes_prices[k] = (data["data"][str(v)]["low"] + data["data"][str(v)]["high"]) / 2

# Functions
def is_valid_lvl(level):
    if level.isdigit():
        if 1 <= int(level) <= 99:
            return True
    else:
        return False
        
def is_valid_exp(experience):
    if experience.isdigit():
        if 0 <= int(experience) < 13034431:
            return True
    else:
        return False
    
def calculate_cost_per_cast(spell, staff):
    for i in runes_for_spell:
        if i[0] == spell[0]:
            air_count = i[1]
            water_count = i[2]
            earth_count = i[3]
            fire_count = i[4]
    if "Strike" in spell[0]:
        misc_rune = "Mind rune"
    elif "Bolt" in spell[0]:
        misc_rune = "Chaos rune"
    elif "Blast" in spell[0]:
        misc_rune = "Death rune"
    air_cost = air_count * runes_prices["Air rune"]
    water_cost = water_count * runes_prices["Water rune"]
    earth_cost = earth_count * runes_prices["Water rune"]
    fire_cost = fire_count * runes_prices["Fire rune"]
    misc_cost = runes_prices[misc_rune]
    if staff == True:
        if "Air" in spell[0]:
            air_cost = 0
        elif "Water" in spell[0]:
            water_cost = 0
        elif "Earth" in spell[0]:
            earth_cost = 0
        elif "Fire" in spell[0]:
            fire_cost = 0
    cost_per_cast = air_cost + water_cost + earth_cost + fire_cost + misc_cost
    return cost_per_cast

# TODO: user input
curr_exp = input("Please enter your current magic experience:\n> ").strip().replace(",","")
while not is_valid_exp(curr_exp):
    curr_exp = input("Please enter a valid experience value:\n> ")

targ_lvl = input("Please enter your target Magic level:\n> ").strip()
while not is_valid_lvl(targ_lvl):
    targ_lvl = input("Please enter a valid Magic level:\n> ").strip()

use_staff = input("Will you be using a staff? (Y/n)\n> ").strip().lower()
if use_staff == "n":
    has_staff = False
else:
    has_staff = True

curr_exp = int(curr_exp)
targ_lvl = int(targ_lvl)

for exp, lvl in inv_exp_table.items():
    if exp < curr_exp:
        curr_lvl = lvl

# TODO: main program
remaining_exp = exp_table[targ_lvl] 

for spell in spell_table:
    if spell[1] < curr_lvl:
        valid_spells.append(spell)

for spell in valid_spells:
    spell[3] = calculate_cost_per_cast(spell, has_staff)
    spell[4] = ceil(remaining_exp / spell[2])
    spell[5] = ceil(spell[3] * spell[4])
    hours_decimal = spell[4] / 1200
    hours = int(str(hours_decimal).split(".")[0])
    minutes = int(float("0."+str(hours_decimal).split(".")[1]) * 60 * 60 // 60)
    time = f"{hours:02d}:{minutes:02d}"
    spell[1] = time

print(f"Total Magic exp needed to reach level {targ_lvl}: {remaining_exp:,}")
print(tabulate(valid_spells, headers=["Spell", "Time Spent Splashing\nHH:MM", "Exp/Cast", "Cost/Cast", "Casts Needed", "Total Cost"], floatfmt=".1f", intfmt=","))

