#raw = 'Python, loops, , strings'
#split_raw = raw.split(',')
#cleaned_raw =  [raw.strip() for raw in split_raw]
#print(cleaned_raw)
def cleaning_text():
    topics = input("Write the list of topics you have studied, separating them with a comma\n")
    cleaned_topics = [topics.strip() for topics in topics.split(',') if topics.strip()]
    if topics:
        print('\nStudy topics')
        for number, topic in enumerate(cleaned_topics, start=1):
            print(f'{number}. {topic}')
    else:
        print("No topics studied")
cleaning_text()

#Cleaning lists
