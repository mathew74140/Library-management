from tkinter import *
from tkinter import messagebox
from backend import LibraryDB

db = LibraryDB('d:/library.db')
selected_id = None
sample = Tk()
sample.title('Library Management System')
sample.geometry('750x500')
sample.configure(bg='#3C148F')
sample.resizable(0,0)
#======functions
def view_command():
    book_list.delete(0, END)
    for row in db.select():
        book_list.insert(END, row)

def search_command():
    book_list.delete(0, END)
    for row in db.search(ent_title.get(), ent_author.get(), ent_year.get(), ent_ISBN.get()):
        book_list.insert(END, row)

def add_command():
    db.insert(ent_title.get(), ent_author.get(), ent_year.get(), ent_ISBN.get())
    view_command()
    clear_entries()

def delete_command():
    global selected_id
    if selected_id is not None:
        db.delete(selected_id)
        view_command()
        clear_entries()
        selected_id = None
    else:
        messagebox.showwarning("Delete Error", "No item selected")

def update_command():
    global selected_id
    if selected_id is not None:
        db.update(selected_id, ent_title.get(), ent_author.get(), ent_year.get(), ent_ISBN.get())
        view_command()
        clear_entries()
        selected_id = None
    else:
        messagebox.showwarning("Update Error", "No item selected")

def get_selected_row(event):
    global selected_id
    try:
        index = book_list.curselection()[0]
        selected_tuple = book_list.get(index)
        selected_id = selected_tuple[0]
        ent_title.delete(0, END)
        ent_title.insert(END, selected_tuple[1])
        ent_author.delete(0, END)
        ent_author.insert(END, selected_tuple[2])
        ent_year.delete(0, END)
        ent_year.insert(END, selected_tuple[3])
        ent_ISBN.delete(0, END)
        ent_ISBN.insert(END, selected_tuple[4])
    except IndexError:
        selected_id = None

def clear_entries():
    ent_title.delete(0, END)
    ent_author.delete(0, END)
    ent_year.delete(0, END)
    ent_ISBN.delete(0, END)



#=========== Labels
lbl_title=Label(sample, text='Title:', font='arial 14 bold', bg='#3C148F')
lbl_title.place(x=20, y=20)
lbl_author=Label(sample, text='Author:', font='arial 14 bold', bg='#3C148F')
lbl_author.place(x=20, y=60)
lbl_year=Label(sample, text='Year:', font='arial 14 bold', bg='#3C148F')
lbl_year.place(x=380, y=20)
lbl_isbn=Label(sample, text='ISBN:', font='arial 14 bold', bg='#3C148F')
lbl_isbn.place(x=380, y=60)
#========== Entry
ent_title = Entry(sample, font='arial 14', width=18)
ent_title.place(x=100, y=20)
ent_author = Entry(sample, font='arial 14', width=18)
ent_author.place(x=100, y=60)
ent_year = Entry(sample, font='arial 14', width=18)
ent_year.place(x=460, y=20)
ent_ISBN = Entry(sample, font='arial 14', width=18)
ent_ISBN.place(x=460, y=60)

#=============== Listbox & Scrollbar
book_list = Listbox(sample, height=15, width=90, bd=3)
book_list.place(x=20, y=120)
scrollbar = Scrollbar(sample)
scrollbar.place(x=568, y=120, height=248)
book_list.configure(yscrollcommand=scrollbar.set)
scrollbar.configure(command=book_list.yview)
book_list.bind('<<ListboxSelect>>', get_selected_row)

#=========== Buttons
btn_view=Button(sample, text='View All', font='arial 12 bold', width=12, command=view_command)
btn_view.place(x=600, y=120)
btn_search=Button(sample, text='Search', font='arial 12 bold', width=12, command=search_command)
btn_search.place(x=600, y=155)
btn_add=Button(sample, text='Add', font='arial 12 bold', width=12, command=add_command)
btn_add.place(x=600, y=190)
btn_update=Button(sample, text='Update', font='arial 12 bold', width=12, command=update_command)
btn_update.place(x=600, y=225)
btn_delete=Button(sample, text='Delete', font='arial 12 bold', width=12, command=delete_command)
btn_delete.place(x=600, y=260)
btn_close=Button(sample, text='Close', font='arial 12 bold', width=12, command=sample.quit)
btn_close.place(x=600, y=295)
sample.mainloop()