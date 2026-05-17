
### Theodore, Matthew, Mihnea
### Steganography Tool
### Started Nov 12, 2025
import io
import random
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

recent_pwd = ""
from io import BytesIO

gui = tk.Tk()
gui.geometry('910x400')
gui.minsize(910, 400)
gui.title("Steganography Tool   V.67.41")
gui.iconbitmap("mango5.ico")
new_storage = None

password = ""

win_length = gui.winfo_screenwidth()
win_height = gui.winfo_screenheight()

frame = tk.Frame(gui, padx=15, pady=15)
frame.grid()

title = tk.Label(frame, text="Steganography Tool   V.67.41")
title.config(font=('calibri', 20))
title.grid(row=0, column=1)

# uploaded img preview
Photo = Image.open('pleaseUploadBetter.png')
tk_Image = Photo.resize((250, 250))
tk_img = ImageTk.PhotoImage(tk_Image)
tk_img_label = tk.Label(frame, image=tk_img)
tk_img_label.grid(row=1, column=0, padx=5, pady=5)
tk_img_label.raw_image = None
tk_img_label.image = None
tk_img_label.unsized_image = None
tk_img_label.raw_image_work = None

# downloaded img preview
Photo2 = Image.open('pleaseUploadOther.png')
tk_Image2 = Photo2.resize((250, 250))
tk_img2 = ImageTk.PhotoImage(tk_Image2)
tk_img_label_2 = tk.Label(frame, image=tk_img2)
tk_img_label_2.grid(row=1, column=2, padx=5, pady=5)
tk_img_label_2.raw_image = None
tk_img_label_2.image = None
tk_img_label_2.unsized_image = None

downloadBuffer = io.BytesIO()

cookies = 0


def upload():
    file = tk.filedialog.askopenfilename(filetypes=[('Image Files', '*.png *.jpg *.jpeg')])
    if file:
        print("SUCCESS!")
        new_img = Image.open(file)
        data = None
        if new_img.format == 'JPEG':
            print("convert")
            png_b = BytesIO()
            new_img = new_img.convert('RGB')
            new_img.save(png_b, format='PNG')
            data = png_b.getvalue()
        if data is not None:
            new_img = Image.open(BytesIO(data))
        if new_img.format == 'PNG':
            print("yay")
        tk_img_resized = new_img.resize((250, 250))
        tk_img_resized_tk = ImageTk.PhotoImage(tk_img_resized)
        tk_img_original_tk = ImageTk.PhotoImage(new_img)
        tk_img_label.raw_image = new_img
        tk_img_label.raw_image_work = file
        if data is not None:
            tk_img_label.raw_image_work = BytesIO(data)
        tk_img_label.image = tk_img_resized_tk
        tk_img_label.unsized_image = tk_img_original_tk
        tk_img_label_2.raw_image = None
        tk_img_label.config(image=tk_img_resized_tk)


def print_it():
    global cookies
    cookies += 1
    # buttonTest.config(text="Test Button: " + str(cookies))


def encode():
    print("Encode button pressed")



    Text_input = str(text_input_hide.get())  # Ask the user what message they want to encode

    # Setting up lists

    binary = []
    Separated_rgb_values = []
    rgbVal_list = []
    pp = []
    x_cor = None  # defining the variable "x_cor" as a Boolean None
    Pos_of_rgb = 0
    rgbVal_l = []
    x_cor = None  # defining the variable "x_cor" as a Boolean None

    # Loading the image that the user wants to encode

    with Image.open(tk_img_label.raw_image_work) as im:
        box_crop = (30, 50, 200, 100)  # Setting the image to a specific size so that we can get the rgb and input message
        crop_img = im.crop(box_crop)  # Actually cropping the image
        List0f_Pixels = list(crop_img.getdata())  # Getting every single RGB value that the cropped image has
    while True:

        for i in range(600):
            x_cor = i
            y_cor = 900
            Encoding_string = Text_input.encode('utf-8')
            Encoded_PixVal = ''.join(format(byte, '08b') for byte in Encoding_string)  # Encoding our message input and
            # putting it into binary by taking each number and reformatting it into an 8 digit binary message with "08b"
            decode_binary = "".join(chr(int(Encoded_PixVal[i:i + 8], 2)) for i in range(0, len(Encoded_PixVal), 8))  #
            # This decodes the binary to regular text by reading the binary and using chr.

        Encoded_PixVal = Encoded_PixVal + "2"
        print(Encoded_PixVal)
        # Takes the right amount of the last RGB values for the message and puts them into a list
        for z in range(0, len(Encoded_PixVal)):
            Spec_pix = str(List0f_Pixels[z][2])
            New_Listofpix = list(Spec_pix)
            Separated_rgb_values.append(New_Listofpix)
            new_pif = Encoded_PixVal[z]  # Takes every binary value
            # Setting the last significant bit of the 3rd RGB values and puts them as the binary message
            len_ofspec_Rgb = (int(len(Separated_rgb_values[z]) - 1))
            for v in range(0, len(Separated_rgb_values)):
                pass
            Separated_rgb_values[v][len_ofspec_Rgb] = new_pif
        #print(Separated_rgb_values)
        # all of this code is taking for example "[2,5,0]" and puts it into the form "[250]"
        joined_rgbValues = ''
        for i in Separated_rgb_values:
            Spacing = ''
            for y in i:
                Spacing += str(y)
            joined_rgbValues += Spacing
            rgbVal_list = []
            #print(len(i))
            length_ofspec_Rgb = len(i)
            length_ofspec_Rg4b = (int(len(Separated_rgb_values[len(i)])))
            #print(joined_rgbValues)
            rgbVal_listp = (int(joined_rgbValues[Pos_of_rgb: Pos_of_rgb + length_ofspec_Rgb]))
            #print(length_ofspec_Rgb)
            Pos_of_rgb += length_ofspec_Rgb
            #print(Pos_of_rgb)
            rgbVal_l.append(rgbVal_listp)
        #print(rgbVal_l)
        # Making a list of a changeable list of pixels with the hidden message inside
        listedList_of_allPix = []
        for i in List0f_Pixels:
            newlist = []
            for wz in i:
                newlist.append(int(wz))
            listedList_of_allPix.append(newlist)
        for zw in range(0, len(rgbVal_l)):
            listedList_of_allPix[zw][2] = rgbVal_l[zw]  # adding the hidden message
        # Replacing the old RGB values in with the new ones
        print(rgbVal_list)
        end_list = [tuple(p) for p in listedList_of_allPix]  # Turning listedList_of_allPix into a tuple which makes it
        # so you're unable to change the values inside

        crop_img.putdata(end_list)  # putting end_list in the cropped section and modifying it
        im.paste(crop_img, box_crop)  # replaces the old with new
        tk_img_label_2.raw_image = im
        tk_img_label_2.image = im.resize((250,250))
        tk_img_label_2.better_image = ImageTk.PhotoImage(tk_img_label_2.image)
        tk_img_label_2.config(image=tk_img_label_2.better_image)
        if x_cor == 599:  # Make sure the program stops and doesn't continue forever
            Get_binary_fromRgb = []
            im.save('LM.png')  # saves the new image with the hidden message
            im.save(downloadBuffer, format='PNG')
            accesing_values = list(crop_img.getdata())  # gets the new RGB values with the message
            print(accesing_values)
            ask_if_decode = input('decode?') #IMPORTANT TO REMOVE ON RELESASE

            for g in range(0, len(rgbVal_l)):
                val = list(str((accesing_values[g][2])))  # gets the RBG value with the binary message inside
                Get_binary_fromRgb.append(val)
            List_for_RgbVal = []
            for x in range(0, len(Get_binary_fromRgb)):
                len_ofspec_Rgb2 = (int(len(Separated_rgb_values[x]) - 1))
                Spacing_and_storeRgbVal = ''
                Take_Binary_val = Get_binary_fromRgb[x][len_ofspec_Rgb2]
                List_for_RgbVal.append(Take_Binary_val)  # puts the binary message in a list
            # combines the list together
            for q in List_for_RgbVal:
                for o in q:
                    if o == "2":
                        break
                    Spacing_and_storeRgbVal += str(o)
            print(Spacing_and_storeRgbVal)  # prints the binary message
            print(len(Spacing_and_storeRgbVal))
            decode_messageOf_image = "".join(chr(int(Spacing_and_storeRgbVal[i:i + 8], 2)) for i in
                                             range(0, len(Spacing_and_storeRgbVal), 8))  # decodes the message
            print(decode_messageOf_image)  # prints the decoded message

            break
        else:
            break


def decode():
    print("Decode button pressed")

    jk = 1
    binary = []
    Separated_rgb_values = []
    rgbVal_list = []

    x_cor = None  # defining the variable "x_cor" as a Boolean None
    # Loading the image that the user wants to encode

    with Image.open(tk_img_label.raw_image_work) as im:
        box_crop = (30, 50, 200,
                    100)  # Setting the image to a specific size so that we can get the rgb and input message
        crop_img = im.crop(box_crop)  # Actually cropping the image
        crop_img.rotate(0)
        List0f_Pixels = list(crop_img.getdata())  # Getting every single RGB value that the cropped image has
        #(182, 183, 182)
        if jk == 1:
            for o in range(0, len(List0f_Pixels)):
                if List0f_Pixels[o][2] != 182:
                    rgbVal_list.append(List0f_Pixels[o][2])
                else:
                    break
            for z in range(0, len(List0f_Pixels)):
                if List0f_Pixels[z][2] != 182:
                    print(List0f_Pixels[z][2])
                    Spec_pix = str(List0f_Pixels[z][2])
                    New_Listofpix = list(Spec_pix)
                    Separated_rgb_values.append(New_Listofpix)
                else:
                    break
            print(rgbVal_list)
            Get_binary_fromRgb = []
            accesing_values = list(crop_img.getdata())  # gets the new RGB values with the message
            print(accesing_values)
            for g in range(0, len(rgbVal_list)):
                val = list(str((accesing_values[g][2])))  # gets the RBG value with the binary message inside
                Get_binary_fromRgb.append(val)
                print(val)
            List_for_RgbVal = []
            for x in range(0, len(Get_binary_fromRgb)):
                len_ofspec_Rgb2 = (int(len(Separated_rgb_values[x]) - 1))
                Spacing_and_storeRgbVal = ''
                Take_Binary_val = Get_binary_fromRgb[x][len_ofspec_Rgb2]
                List_for_RgbVal.append(Take_Binary_val)  # puts the binary message in a list

            # combines the list together
            jk_sp = ''
            for q in List_for_RgbVal:
                for o in q:
                    Spacing_and_storeRgbVal += str(o)
            jk_sp += Spacing_and_storeRgbVal

            print(jk_sp)  # prints the binary message
            decode_messageOf_image = "".join(
                chr(int(jk_sp[i:i + 8], 2)) for i in range(0, len(jk_sp), 8))  # decodes the message
            print(decode_messageOf_image)  # prints the decoded message


def download():
    print("Download button pressed")
    if tk_img_label_2.raw_image:
        tk_img_label_2.raw_image.save("encoded.png")
        save_file = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[('Image Files', '*.png *.jpg *.jpeg')],
            title="Save your encoded image..."
        )
        if save_file:
            tk_img_label_2.raw_image.save(save_file)
            print("image_saved")


def generate_pwd(pwd):
    pwd = []

    letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u",
               "v", "w", "x", "y", "z",
               "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U",
               "V", "W", "X", "Y", "Z"]
    numbers = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
    symbols = ["~", "`", "!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "+", "=",
               "[", "]", "{", "}", "|", "/", ":", ";", "'", ">", "<", "?", ",", ".", "+"]

    characters = 12
    content = letters + numbers + symbols
    while characters > 0:
        pwd.append(random.choice(content))
        characters -= 1

    pwd = "".join(pwd)

    return (pwd)


def pwd_window():
    global new_storage
    if not new_storage is None:
        new_storage = new_storage.destroy()
        new_storage = None
    print("GENERATION button pressed")
    pwdgen_win = tk.Toplevel()
    new_storage = pwdgen_win
    pwdgen_win.title("Generating Password... Steganography Tool   V.67.41")
    x_to_open = str(int(gui.winfo_x() + (gui.winfo_width() / 3)))  # str(int(gui.winfo_width()/2 - 50))
    y_to_open = str(int(gui.winfo_y() + (gui.winfo_height() / 4.5)))  # str(int(gui.winfo_height()/2 - (150/2)))
    pwdgen_win.geometry('300x300+' + x_to_open + '+' + y_to_open)
    pwdgen_win.minsize(300, 300)
    pwdgen_win.iconbitmap("mango5.ico")

    pwdgen_title = tk.Label(pwdgen_win, text="Generate:")
    pwdgen_title.config(font=('calibri', 20))
    pwdgen_title.grid(row=0, column=0, sticky=tk.N)
    pwdgen_desc = tk.Label(pwdgen_win,
                           text="Having a password lets you keep your messages safe. Let's generate you a password!")
    pwdgen_desc.config(font=('calibri', 15), wraplength=300)
    pwdgen_desc.grid(row=1, column=0, sticky=tk.N)

    pwgen_win_frame = tk.Frame(pwdgen_win)
    pwgen_win_frame.grid(row=2, column=0, sticky=tk.N)

    def update_pwd():  # updates input box on main interface to show randomized password
        text_input_passwd.delete(0, tk.END)
        text_input_passwd.insert(0, recent_pwd)

    def generate():  # creates the password and saves it as recent_password
        global recent_pwd
        recent_pwd = generate_pwd(password)
        print(recent_pwd)

        pwd_display = tk.Label(pwgen_win_frame, text="   Password: " + str(recent_pwd) + ("   "))
        pwd_display.config(font=('calibri', 15))
        pwd_display.grid(row=3, column=1, pady=1)

    gen_button = tk.Button(pwgen_win_frame, text="Generate", command=generate)
    gen_button.config(font=('calibri', 20))
    gen_button.grid(row=1, column=1)

    apply_button = tk.Button(pwgen_win_frame, text="   Apply   ", command=update_pwd)
    apply_button.config(font=('calibri', 20))
    apply_button.grid(row=2, column=1)


def help_window():
    global new_storage
    if not new_storage is None:
        new_storage = new_storage.destroy()
        new_storage = None
    print("HELP button pressed")
    help_window = tk.Toplevel()
    new_storage = help_window
    help_window.title("Help: Steganography Tool   V.67.41")
    x_to_open = str(int(gui.winfo_x() + (gui.winfo_width() / 3)))  # str(int(gui.winfo_width()/2 - 50))
    y_to_open = str(int(gui.winfo_y() + (gui.winfo_height() / 4.5)))  # str(int(gui.winfo_height()/2 - (150/2)))
    help_window.geometry('300x300+' + x_to_open + '+' + y_to_open)
    help_window.minsize(300, 300)
    help_window.iconbitmap("mango5.ico")

    help_title = tk.Label(help_window, text="Help:")
    help_title.config(font=('calibri', 20))
    help_title.grid(row=0, column=0, sticky=tk.N)
    help_description = tk.Label(help_window,
                                text="Welcome to the new cutting-edge Mangonography Tool! Import an image using the upload button and insert a message in order to encrypt a message in your picture. Feel free to download the result and share this with your friends!")
    help_description.config(font=('calibri', 15), wraplength=300)
    help_description.grid(row=1, column=0)


# buttonTest =tk.Button(frame, text="Test Button: " + str(cookies), command=printIt)
# buttonTest.config(font=('calibri', 25))
# buttonTest.grid(row=0, column=1)

upload_button = tk.Button(frame, text="Upload Image", command=upload)
upload_button.config(font=('calibri', 20))
upload_button.grid(row=2, column=0)

download_button = tk.Button(frame, text="Image Download", command=download)
download_button.config(font=('calibri', 20))
download_button.grid(row=2, column=2)

# eframe stands for entry frame, I use the e frame to hold the entry fields
e_frame = tk.Frame(frame)
e_frame.grid(row=1, column=1)

e_title_passwd = tk.Label(e_frame, text="Password: ")
e_title_passwd.config(font=('calibri', 15))
e_title_passwd.grid(row=1, column=0, pady=1)

genpwdwin_button = tk.Button(e_frame, text="∗", command=pwd_window)
genpwdwin_button.config(font=('calibri', 10))
genpwdwin_button.grid(row=1, column=2, padx=5, pady=5)

text_input_passwd = tk.Entry(e_frame)
text_input_passwd.config(font=('calibri', 15), width=15)
text_input_passwd.grid(row=1, column=1, pady=1)

e_title_hide = tk.Label(e_frame, text="Text to Hide: ")
e_title_hide.config(font=('calibri', 15))
e_title_hide.grid(row=0, column=0, pady=1)

text_input_hide = tk.Entry(e_frame)
text_input_hide.config(font=('calibri', 15), width=15)
text_input_hide.grid(row=0, column=1, pady=1)

e_title_hidden = tk.Label(e_frame, text="Decoded Text: ")
e_title_hidden.config(font=('calibri', 15))
e_title_hidden.grid(row=2, column=0, pady=1)

text_input_hidden = tk.Entry(e_frame)
text_input_hidden.config(font=('calibri', 15), width=15)
text_input_hidden.grid(row=2, column=1, pady=1)

text_input_hidden.delete(0, tk.END)
text_input_hidden.insert(0, "Decoded text will go here.")

# bframe stands for button frame
b_frame = tk.Frame(frame)
b_frame.grid(row=2, column=1)
b_frame.grid(row=2, column=1)

encode_button = tk.Button(b_frame, text="Encode", command=encode)
encode_button.config(font=('calibri', 18))
encode_button.grid(row=0, column=1, padx=5, pady=5)

decode_button = tk.Button(b_frame, text="Decode", command=decode)
decode_button.config(font=('calibri', 18))
decode_button.grid(row=0, column=2, padx=5, pady=5)

help_button = tk.Button(frame, text="  ?  ", command=help_window)
help_button.config(font=('calibri', 15))
help_button.grid(row=0, column=2, sticky=tk.E, padx=15)

gui.mainloop()



