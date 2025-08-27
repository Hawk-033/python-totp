import pyotp, time

# Secret key
secret = pyotp.random_base32()

#generate the 6 digit code 
totp = pyotp.TOTP(secret)

print("Secret:", secret)
print("Current 2FA code:", totp.now())

time.sleep(30)
print("Next code:", totp.now())
