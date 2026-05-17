from PIL import Image

ask_howLong = int(input('w'))
# Setting up lists
jk = 1
binary = []
Separated_rgb_values = []
rgbVal_list = []

x_cor = None  # defining the variable "x_cor" as a Boolean None
# Loading the image that the user wants to encode

with Image.open('LOLOLO.png') as im:
    box_crop = (30, 50, 200, 100)  # Setting the image to a specific size so that we can get the rgb and input message
    crop_img = im.crop(box_crop)  # Actually cropping the image
    crop_img.rotate(0)
    List0f_Pixels = list(crop_img.getdata())  # Getting every single RGB value that the cropped image has

    if jk == 1:
        for o in range(0, ask_howLong):
            rgbVal_list.append(List0f_Pixels[o][2])
        for z in range(0, ask_howLong):
            Spec_pix = str(List0f_Pixels[z][2])
            New_Listofpix = list(Spec_pix)
            Separated_rgb_values.append(New_Listofpix)
        Get_binary_fromRgb = []
        accesing_values = list(crop_img.getdata())  # gets the new RGB values with the message
        print(accesing_values)
        for g in range(0, len(rgbVal_list)):
            val = list(str((accesing_values[g][2])))  # gets the RBG value with the binary message inside
            Get_binary_fromRgb.append(val)

        List_for_RgbVal = []
        for x in range(0, len(Get_binary_fromRgb)):
            len_ofspec_Rgb2 = (int(len(Separated_rgb_values[0]) - 1))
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
        decode_messageOf_image = "".join(chr(int(jk_sp[i:i + 8], 2)) for i in range(0, len(jk_sp), 8))  # decodes the message
        print(decode_messageOf_image)  # prints the decoded message

