topics = ['Python', 'Java', 'C sharp', 'Golang', 'Rust']
topics.append('JavaScript')
topics.remove('C sharp')
print(topics[3])
#topics[9]
print(sorted(topics))
#We can't print a topic with an index of 9 because we only have 5 items with index starting from 0 which
#makes the index end at 4. So an index of 9 doesn't exist