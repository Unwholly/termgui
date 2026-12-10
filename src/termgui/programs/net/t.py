from baseende import BaseEnde

e = BaseEnde('untitled.png')
print(e._getpixelsflat(0,16))
e._setpx((0,0),(1,2,3))
print(e._getpixelsflat(0,16))