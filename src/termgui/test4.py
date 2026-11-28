from ansicli import Cursor, Erase
print(Erase.ERSCREEN)
print(Cursor.goto(0,0), 'a')
print(Cursor.goto(1,0), 'b')
print(Cursor.goto(1,1), 'c')
print(Cursor.goto(2,2), 'd')
print(Cursor.goto(3,1), 'e')