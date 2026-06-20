# Mini Chat System using OOP
# Features:
# - User joins chat room
# - User leaves chat room
# - Send messages
# - View chat history
class User:
    def __init__(self,name):
        self.name=name
class Message:
    def __init__(self,sender,text):
        self.sender=sender
        self.text=text

class ChatRoom():
    def __init__(self):
        self.users=[]
        self.messages=[]
    def join(self):
        user=input("Enter your name to join the chat room:")
        self.users.append(user)
        print(f"{user} joined the chat room")
    def leave(self):
        user=input("Enter your name to leave the chat room:")
        if user in self.users:
            self.users.remove(user)
            print(f"{user} left the chat room")
        else:
            print(f"{user} is not present in the chat room")
    def send_msg(self):
        name=input("Enter your name to send message:")
        msg=input("Enter you message:")
        if name in self.users:
            message= Message(name, msg)
            self.messages.append(message)
            print(f"{name}:{msg}")
        else:
            print(f"{name} does not exsist!")
    def chat_history(self):
        print(f"Chat History:")
        for msg in self.messages:
            print(f"{msg.sender}:{msg.text}")

room=ChatRoom()
room.join()
room.join()
room.join()

room.send_msg()
room.send_msg()
room.send_msg()

room.chat_history()
room.leave()