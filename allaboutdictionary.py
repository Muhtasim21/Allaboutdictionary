'''

student_info={"name":"muhtasim", "grade":7, "city":"chattogram", "age":10}
print(student_info)

student_info["age"]=14
print(student_info)

student_info["hobby"]="football"
print(student_info)

student_info.pop("age")
print(student_info)

print(len(student_info))
#student_info.clear()
#print(student_info)

for key,value in student_info.items():
    print(key,":",value)

'''





'''

test_dict = {"codingal" : 2, "is" : 2, "best" : 2, "for" : 2, "coding" : 1}
print("the original dictionary :" + str(test_dict))

k = 2
res = 0

for key in test_dict:
    if test_dict[key] == k:
        res = res + 1

print("Frequency of k is :", + str(res))

'''




country_code = {"France" : "0007",
                "United Kingddom" : "0005",
                "Bangladesh" : "0036"}



print("country code for France-")
print(country_code.get("France", "not found"))

print("country code for Japan-")
print(country_code.get("japan", "not found"))

