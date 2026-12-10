class Inson():
    def init(self,last_name,frist_name,age):
        self.last_name = last_name
        self.frist_name = frist_name
        self.age = age
    def get_info(self):
        n = f"last_name {self.last_name}\n"
        n += f"first_name {self.frist_name}\n"
        n += f"age {self.age}\n"
        return n