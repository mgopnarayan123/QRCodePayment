import qrcode


# Taking UPID as Input
upi_id=input("Enter Your UPI ID =")

#upi://pay?pa=UPI_ID& pn=Name&am=Amount&cn=CURRENCY&tn=Message
# defining The Payment URL based on the UPI ID and Payment App
# you can modify these URLs Based on the payment apps you want to support

phonepe_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
googlepay_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
paytm_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'


#Create QR Code for each payment app
phonepe_qr=qrcode.make(phonepe_url)
googlepay_qr=qrcode.make(googlepay_url)
paytm_qr=qrcode.make(paytm_url)


#save the QR Code to image file(optional)
phonepe_qr.save('phonepe_qr.png')
googlepay_qr.save('googlepay_qr.png')
paytm_qr.save('paytm_qr.png')

#Display The QR Codes(you may need to install pillow )
phonepe_qr.show()
googlepay_qr.show()
paytm_qr.show()