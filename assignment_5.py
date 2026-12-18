import json
from math import ceil

def parse_line(line):
 
     parts = line.rstrip("\r\n").split(",")
     if len(parts) != 2:
        raise ValueError("expected 2 values")
colour = parts[0].strip().lower()
litres_text = parts[1].strip()
if not litres_text.isdigit():
    raise ValueError("litres must be a whole number")
litres = int(litres_text)
 if litres < 1 or litres > 100:
      raise ValueError("litres must be from 1 to 100")   
row_entry = (colour, litres)
return row_entry

def vans_needed(litres):
    return ceil(litres / 30)

def load_totals(filename):
    try:
        with open(filename) as f:
            totals_map = json.load(f)
    except FileNotFoundError:
        return {}
    return totals_map

assert parse_line("white,40\n") == ("white", 40)
assert parse_line(" Green , 7 ") == ("green", 7)
assert vans_needed(70) == 3
assert vans_needed(60) == 2
assert vans_needed(1) == 1
assert load_totals("no_such_file.json") == {}

totals = load_totals("totals.json")

lines = []
found = True
try:
    with open("today.csv") as f:
       f.readline() 
     for line in f:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False     

 if found:
    accepted = 0
    rejected = 0
    today_litres = 0
    errors = []
    for number, line in enumerate(lines, start=2):
          if line.strip() == "":
            continue
        try:
            colour, litres = parse_line(line)
        except ValueError as error:
            rejected += 1 
             errors.append(f"line {number}: {error}")
        else:
            totals[colour] = totals.get(colour, 0) + litres
            today_litres += litres
            accepted += 1
       with open("errors.txt", "w") as f:
        for message in errors:
            f.write(message + "\n")
         with open("totals.json", "w") as f:
        json.dump(totals, f, indent=2)

    with open("history.txt", "a") as f:
        f.write(f"{accepted} accepted, {rejected} rejected, {today_litres} litres\n")
         print(f"Accepted orders: {accepted}")
    print(f"Rejected orders: {rejected}")
    print(f"Litres today: {today_litres}")
    print(f"Vans needed: {vans_needed(today_litres)}")
      if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        top_colour = None
        top_litres = 0   
        for colour, litres in totals.items():
            print(f"  {colour}: {litres}")
            if top_colour is None or litres > top_litres:
                top_colour = colour
                top_litres = litres
        print(f"Top colour: {top_colour} ({top_litres} litres)")
  
