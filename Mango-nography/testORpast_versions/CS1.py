from PIL import Image

Text_input = input("What do you want to encode?")  # Ask the user what message they want to encode

# Setting up lists

binary = []
Separated_rgb_values = []
rgbVal_list = []
pp = []
x_cor = None  # defining the variable "x_cor" as a Boolean None
Pos_of_rgb = 0
rgbVal_l = []
e = []
# Loading the image that the user wants to encode

with Image.open('w.png') as im:
    box_crop = (30, 50, 200, 100)  # Setting the image to a specific size so that we can get the rgb and input message
    crop_img = im.crop(box_crop)  # Actually cropping the image
    crop_img.rotate(0)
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

        print(Separated_rgb_values)
    # all of this code is taking for example "[2,5,0]" and puts it into the form "[250]"
    joined_rgbValues = ''
    for i in Separated_rgb_values:
        Spacing = ''
        for y in i:
            Spacing += str(y)
        joined_rgbValues += Spacing
        rgbVal_list = []
        print(len(i))
        length_ofspec_Rgb = len(i)
        length_ofspec_Rg4b = (int(len(Separated_rgb_values[len(i)])))
        print(joined_rgbValues)
        rgbVal_listp = (int(joined_rgbValues[Pos_of_rgb: Pos_of_rgb + length_ofspec_Rgb]))
        print(length_ofspec_Rgb)
        Pos_of_rgb += length_ofspec_Rgb # adds each value together and puts it so it separates correctly while not having any problems when using for loops
        print(Pos_of_rgb)
        rgbVal_l.append(rgbVal_listp)
    print(rgbVal_l)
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
    if x_cor == 599:  # Make sure the program stops and doesn't continue forever
        Get_binary_fromRgb = []
        im.save('LOLOLO.png')  # saves the new image with the hidden message
        accesing_values = list(crop_img.getdata()) # gets the new RGB values with the message
        print(accesing_values)
        ask_if_decode = input('decode?')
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
                Spacing_and_storeRgbVal += str(o)
        print(Spacing_and_storeRgbVal)  # prints the binary message
        print(len(Spacing_and_storeRgbVal))
        decode_messageOf_image = "".join(chr(int(Spacing_and_storeRgbVal[i:i + 8], 2)) for i in range(0, len(Spacing_and_storeRgbVal), 8))  # decodes the message
        print(decode_messageOf_image)  # prints the decoded message

        break
    else:
        break
