
# LIST - square bracket []
# DICT - curly bracket {}
# Tuple - parenthesis ()
# set = {}

# vaibhav_marks
# math, science, arts

# 100 student

# List - basic nature (ordered - sequential)
# Duplicates allowed
# indexed - always start with 0

#set - basic nature (does not allow duplicates)
# not ordered, not index
#vaibhav_marks = { 67, 90, 95, 90, 67, 78, 100 }
      #          0   1   2   3   4
#print(vaibhav_marks)


# dict - key and value
# key cannot be duplicate but value can duplicate
# vaibhav_mark = {
#     "math" : 78,
#     "science" : 90,
#     "arts":98,
# }
# vaibhav_mark["math"] = 100
# print(vaibhav_mark["math"])

# students
allMarks = {
    "1" : {
        "name": "vaibhav",
        "class"  : "10",
        "section" : "B",
        "marks" : {
            "unitTest" : {
                "math" : 10,
                "science" : 30
            },
            "half" : {
                "math" : 10,
                "science" : 30
            },
            "final" : {
                "math" : 10,
                "science" : 30
            }
        }
    },
    "2" : {
        "name": "vaibhav",
        "class"  : "10",
        "section" : "B",
        "marks" : {
            "unitTest" : {
                "math" : 10,
                "science" : 30
            },
            "half" : {
                "math" : 10,
                "science" : 30
            },
            "final" : {
                "math" : 10,
                "science" : 30
            }
        }
    }
}
print(allMarks["1"]["marks"]["half"])

















