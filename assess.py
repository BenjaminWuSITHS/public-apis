import json

with open("jikan.json", "r", encoding="utf-8") as f:
    data = json.load(f)

anime_list = data["data"]   # a list of 25 anime (each one is a dictionary)


# ------------------------------------------------------------
# Q1. Filtering and counting
# Print the title and score of every anime with a score
# greater than 9.0. Then print how many there were.
# ------------------------------------------------------------

for anime in anime_list:
    if anime['score'] > 9.0:
        print(anime['title'])


# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average score of all the anime
# in the list. Round the answer to 2 decimal places.
# ------------------------------------------------------------

final =0
for anime in anime_list:
    final += anime['score']
print(round(final/len(anime_list),2))


# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the title and episode count of the anime that has the
# most episodes.
# Hint: look closely at the "episodes" values. Does every
# anime have a number?
# ------------------------------------------------------------
lists=[]

for i in anime_list:
    if i['episodes'] != None:
        lists.append(i['episodes'])
for i in anime_list:
    if max(lists) == i['episodes']:
        print(max(lists), i["title"])



# ------------------------------------------------------------
# Q4. Nested lists
# Each anime has a "genres" list. Each item in that list is a
# dictionary with a "name" key (for example, "Comedy").
# Print the title of every anime that has the genre "Comedy".
# ------------------------------------------------------------

for i in anime_list:
    for b in range(len(i['genres'])):
        if i['genres'][b]['name'] == "Comedy":
            print(i['title']) 


users = [
    {"name": "Alice", "role": "admin"},
    {"name": "Bob", "role": "user"},
    {"name": "Charlie", "role": "admin"},
    {"name": "David"},
    {"name": "Eve", "role": "moderator"}
]

for user in users:
    if "role" in user:
        if user['role'] == 'admin':
            print(user['name'])

# or

for user in users:
    try:
        if user['role'] == 'admin':
            print(user['name'])
    except KeyError:
        continue

# ============================================================
# Python Exam: Store Orders
# Name: ______________________    Date: ______________
# ============================================================
# Write your code in the space under each question.
# Use print() so your output is visible.
#
# "data" is a list of 9 orders. Each order is a dictionary with a
# "name" and a list of "items". Each item is a dictionary.

data2 = [
    {"name": "Order 1", "items": [
        {"sku": "A1", "price": 89.99, "weight": "2.5", "tags": ["fragile", "electronics"]},
        {"sku": "A2", "price": 24.5, "weight": "12", "tags": ["heavy"]},
    ]},
    {"name": "Order 2", "items": [
        {"sku": "B1", "price": 12.0, "weight": "0.4", "tags": ["perishable"]},
    ]},
    {"name": "Order 3", "items": [
        {"sku": "C1", "price": 35.0, "weight": "1.2", "tags": ["fragile"]},
        {"sku": "C2", "price": 18.75, "weight": "8", "tags": ["gift", "heavy"]},
    ]},
    {"name": "Order 4", "items": [
        {"sku": "D1", "price": 249.0, "weight": "5.1", "tags": ["electronics", "fragile"]},
        {"sku": "D2", "price": 9.99, "tags": ["gift"]},
        {"sku": "D3", "price": 15.0, "weight": "0.3", "tags": ["perishable", "gift"]},
    ]},
    {"name": "Order 5", "items": [
        {"sku": "E1", "price": 55.0, "weight": "20", "tags": ["heavy"]},
    ]},
    {"name": "Order 6", "items": [
        {"sku": "F1", "price": 7.5, "weight": "0.1", "tags": ["gift"]},
        {"sku": "F2", "price": 129.0, "tags": ["electronics"]},
    ]},
    {"name": "Order 7", "items": [
        {"sku": "G1", "price": 42.0, "weight": "3.3", "tags": ["fragile", "gift"]},
        {"sku": "G2", "price": 19.99, "weight": "6", "tags": ["heavy", "perishable"]},
        {"sku": "G3", "price": 3.5, "weight": "0.2", "tags": ["perishable"]},
    ]},
    {"name": "Order 8", "items": [
        {"sku": "H1", "price": 300.0, "weight": "15", "tags": ["electronics", "fragile", "heavy"]},
    ]},
    {"name": "Order 9", "items": [
        {"sku": "I1", "price": 22.0, "weight": "1.0", "tags": ["gift"]},
        {"sku": "I2", "price": 64.0, "weight": "9.5", "tags": ["heavy", "fragile"]},
    ]},
]


# ------------------------------------------------------------
# Q1. Filtering and counting (nested lists)
# Print the order name, sku, and price of every item with a
# price greater than 50. Then print how many items there were.
# ------------------------------------------------------------
total=0
for item in data2:
    if item["items"][0]['price'] > 50:
        print(f"name: {item['name']}, sku: {item['items'][0]['sku']}, ${item['items'][0]['price']}")
        total +=1
print(f"total items is {total}")
# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average "weight" of all the items.
# Round the answer to 2 decimal places.
# Hint: look closely at the "weight" values. Does every item
# have a weight? What type of data is weight stored as?
# ------------------------------------------------------------
weight=0
itemswithweight=0
for item in data2:
    for products in item["items"]:
        try:
            weight += float(products['weight'])
            itemswithweight += 1
        except KeyError:
            continue
print(f"average weight is:{round(weight/itemswithweight,2)}")
# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the sku of the most expensive item, its price, and the
# name of the order it belongs to.
# ------------------------------------------------------------
listy=[]
for item in data2:
    listy.append(item['items'][0]['price'])
for item in data2:
    if item['items'][0]['price'] == max(listy):
        print(f"${max(listy)} SKU: {item['items'][0]['sku']}, name: {item['name']}")
# ------------------------------------------------------------
# Q4. Counting with a dictionary
# Each item has a "tags" list (for example, ["fragile", "gift"]).
# Build a dictionary that counts how many times each tag
# appears across ALL the items in ALL the orders.
# Print the dictionary at the end.
# ------------------------------------------------------------
tags={}
existingtags=[]
for item in data2:
    for tag in item['items'][0]['tags']:
        if tag not in existingtags:
            existingtags.append(tag)
for taggs in existingtags:
    tags[taggs] = 0
for item in data2:
    for tag in item['items'][0]['tags']:
        for i in range(len(existingtags)):
            if existingtags[i] == tag:
                tags[existingtags[i]] += 1
print(tags)
