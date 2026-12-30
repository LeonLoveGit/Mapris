# Module:
# Description:

import tkinter as tk
from tkinter import ttk
from database import *
from constants import *
from tkinter import messagebox

# Class:            tkgameover
# Description:
class tkgameover:
    def __init__(self , score):



        self.admin_link = dbinterface()

        self.admin_link.load_high_scores()

        self.score = score


        self.root = tk.Tk()
        self.root.geometry("500x600")
        self.root.minsize(500, 600)
        self.root.maxsize(500, 600)




        self.root.protocol('WM_DELETE_WINDOW', self.xpressed)

        self.golabel = tk.Label(self.root, text=dbinterface.current_text[5])
        self.golabel.place(x=5, y=0)
        self.golabel.config(font=('Helvetica bold', FONT_LARGE))

        self.droplabel = tk.Label(self.root, text=(dbinterface.current_text[6] + " " + str(self.score)))

        self.droplabel.place(x=250, y=100 ,  anchor='center')
        self.droplabel.config(font=('Helvetica bold', FONT_MEDIUM))

        self.enter_label = tk.Label(self.root, text=dbinterface.current_text[7])
        self.enter_label.place(x=20, y=115)
        print(self.droplabel.winfo_width())

        self.name_entry = tk.Entry(self.root, text=dbinterface.current_text[8])
        self.name_entry.place(x=20, y=135, width=300, height=25)

        self.enter_button = tk.Button(self.root, text=dbinterface.current_text[11], command=self.enter)
        self.enter_button.place(x=350, y=130, width=75, height=35)

        self.table = ttk.Treeview(self.root, columns=['Name', 'Score'])

        self.table.heading('#0', text=dbinterface.current_text[8])
        self.table.heading('Name', text=dbinterface.current_text[9])
        self.table.heading('Score', text=dbinterface.current_text[10])
        self.table.column('#0', width=50)
        self.table.column('Name', width=225)
        self.table.column('Score', width=225)
        self.table.place(x=0, y=200, width=500, height=400)

        self.sorted_score_list = self.admin_link.allscores

        self.display_table()







    def merge_sort(self , list):
        if len(list) > 1:
            mid = len(list) // 2
            lefthalf = list[:mid]
            righthalf = list[mid:]


            self.merge_sort(lefthalf)
            self.merge_sort(righthalf)

            i = j = k = 0
            while i < len(lefthalf) and j < len(righthalf):
                if lefthalf[i][1] > righthalf[j][1]:
                    list[k] = lefthalf[i]
                    i = i + 1
                else:
                    list[k] = righthalf[j]
                    j = j + 1
                k = k + 1

            while i < len(lefthalf):
                list[k] = lefthalf[i]
                i = i + 1
                k = k + 1

            while j < len(righthalf):
                list[k] = righthalf[j]
                j = j + 1
                k = k + 1







    def display_table(self):

        print(self.sorted_score_list)

        self.merge_sort(self.admin_link.allscores)



        for x in range(min(10 , len(self.sorted_score_list))):


            self.table.insert('', 'end', text=str(x + 1), values=[self.sorted_score_list[x][0] , self.sorted_score_list[x][1]])





    def enter(self):



        if self.entry_validation(self.name_entry.get()):
            self.admin_link.add_score(self.name_entry.get() , self.score)
            self.root.destroy()
        else:
            messagebox.showinfo('Invalid Name', 'Please type a name which only contains numbers and letters')
            self.name_entry.delete(0, len(self.name_entry.get()))








    def entry_validation(self , content):
        valid = True

        if len(content) == 0:
            valid = False
        else:
            for character in content:
                if not character.isalpha() and not character.isdigit():
                    valid = False

        return valid






    def xpressed(self):
        pass



    def show(self):
        #self.display_table()
        self.root.mainloop()