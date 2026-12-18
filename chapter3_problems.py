# problem 1
sajid_friends = {"Karim","Rahim","Sujon","Lita"}
mahi_friends = {"Sujon","Mina","Lita","Akib"}
mutual_friends = sajid_friends & mahi_friends
print("Mutual friends: ", mutual_friends)

only_sajid_friends = sajid_friends - mahi_friends
print("Only Sajid's friends: ", only_sajid_friends)

# problem 2
post1_tags = {"python", "coding", "tutorial"}
post2_tags = {"python", "job", "career"}
post3_tags = {"coding", "life", "career"}

master_tag_list = post1_tags | post2_tags | post3_tags
print("Master tag list: ", master_tag_list)