class Node:
    __item_data = {}
    
    __user_data = {}


    @classmethod

    @classmethod
    def issue_item(cls , item_id:int ,  item_copies:int) -> dict:
        if item_copies < 0:
            print("copies must be greater than Zero.")
        if cls.__item_data[item_id]:
          cls.__item_data[item_id][item_copies] += item_copies
        else:
            cls.__item_data[item_id] = item_copies

        return item_data
    
    @classmethod
    def delete_item(cls , user_id , item_id):
        pass







    # def 


add_item = Node()
add_item.issue_item()

# 1 2 3 4 5 6
# issue 
# 1 = avalablity = false

# item_id
# user_id
# item_id - user_id - avaliablity - issue_date  - expiry_date


data = {
    "item_id" : "",
    "user_id" : "",
}

item_data = {
    "item_id" : "",   #   int 
    "avaliablity"  : "" #  bool
    #  if no 
    "check"
    
}