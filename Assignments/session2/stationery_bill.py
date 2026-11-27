"""
My name is Priyansh Patel
Today's date is November 25.
"""

notebook_qty = 5
notebook_rate = 64
pen_box_qty = 2
pen_box_rate =148
file_qty = 1
file_rate =165

noteboook_price = notebook_qty*notebook_rate
pen_price = pen_box_qty*pen_box_rate
file_price = file_qty*file_rate

#Total price for notebook
print(noteboook_price)

#Total price for pens
print(pen_price)

#total price for files
print(file_price)

discount_rate = 0.05
gst_rate = 0.05

notebook_final = noteboook_price - (noteboook_price*discount_rate)
notebook_final += (notebook_final*gst_rate)

pen_final = pen_price - (pen_price*discount_rate)
pen_final += (pen_final*gst_rate)

file_final = file_price - (file_price*discount_rate)
file_final += (file_final*gst_rate)

print(notebook_final + pen_final + file_final)

bill_status = "PAID"




