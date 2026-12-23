topic_list = input("What are the topics you have studied? You can repeat topics if you studied it more than once.\n")
print(topic_list)
unique = set([topic_list.strip().lower() for topic_list in topic_list.split(',') if topic_list.strip()])
print(unique)
if "python" in unique:
    print("Successfully studied")
else:
    print("Study Python")