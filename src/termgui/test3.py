from objs.utils import Utils as u

def a(**kw):
    print(kw, type(kw))
    print(u.valordef(kw,'k',9))
    print(u.valordef(kw,'b',23))

a(k=-1)