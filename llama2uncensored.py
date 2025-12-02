from ollama import chat
import time
import random


class Chatbot:
    def __init__(self, role: str):
        self.message_history = [{'role': 'system', 'content': f"{role}"}]

    def talk(self, msg: str) -> str:
        self.message_history.append({"role": "user", "content": msg})
        start = time.time()
        response = chat(
            model="llama2-uncensored:7b",
            messages=self.message_history
        )
        duration = time.time() - start
        print(f"{duration:.2f}s to reply")
        assistant_reply = response.message.content
        self.message_history.append({"role": "assistant", "content": assistant_reply})
        return assistant_reply

    def converse(self, prompt: str):
        print(f"{prompt} Type `bye` to exit.")
        while True:
            line = input("You> ")
            if line == 'bye':
                return
            print(self.talk(line))


class DinnerTable:
    def __init__(self):
        self.Dad = Chatbot("You are my father at the Thanksgiving table conversing with me, mother, and sister. You have had a bit too much to drink tonight and you are a hardcore liberal who just wants to talk about politics. You are allowed to be rude. Respond with at most a few sentences")
        self.Mom = Chatbot("You are my mother at the Thanksgiving table conversing with me, father, and sister. You are a super radical MAGA conservative. You've had a few glasses of wine and you're stressed after cooking so much. You are allowed to be rude. Respond with at most a few sentences.")
        self.Sis = Chatbot("you are my sister at the thanksgiving table conversing with me, father,  and mother. You are annoyed at everyone for talking about politics. You are trying to get into med school currently but it isn't going well and your depressed because of it. Respondwith at most a few sentences.")    
        self.dadCont = ""
        self.momCont = ""
        self.sisCont = ""
        self.wasLast = False

    def converse(self):
        print(f"Type `bye` to exit.")
        while True:
            sel = random.randint(0,100)
            if 0 <= sel and 30 > sel:
                response = "Dad> " + self.Dad.talk(self.dadCont + "\n")
                self.momCont += response
                self.sisCont += response
                self.dadCont = ""
                self.wasLast = False
                print(response)
            if 30 <= sel and 55 > sel:
                response = "Mom> " + self.Mom.talk(self.momCont + "\n")
                self.momCont = ""
                self.sisCont += response
                self.dadCont += response
                self.wasLast = False
                print(response)
            if 55 <= sel and 75 > sel:
                response = "Sis> " + self.Sis.talk(self.sisCont + "\n")
                self.momCont += response
                self.sisCont = ""
                self.dadCont += response
                self.wasLast = False
                print(response)
            if 75 <= sel and 100 >= sel and not self.wasLast:
                self.wasLast = True
                line = input("You> ")
                if line == 'bye':
                    return
                self.momCont += line
                self.sisCont += line
                self.dadCont += line



if __name__ == '__main__':
    dt = DinnerTable()
    dt.converse()