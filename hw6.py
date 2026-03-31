from tkinter import*

root= Tk()

root.geometry("300x300")

btn= Button(root, text = 'login', bd = '5', bg = "green")
btn2 = Button(root, text= "cancel", bd= '5', bg = "red", command= root.destroy)

user_name = Label(root, text= "Username ").place(x=40, y=20)

user_name_box = Entry(root, width= 15, bd= 5 ).place(x=140, y=20)

pass_word = Label(root, text= "Password ").place(x=40, y= 70)

pass_word_box = Entry(root, width= 15, bd=5, show= "#" ).place(x=140, y=70)

btn.pack(side='right')
btn2.pack(side='right')

root.mainloop()
