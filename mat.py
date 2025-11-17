def faktoriyel(sayi):
    sonuc=1
    for i in range(1,sayi+1):
        sonuc=sonuc*i
    return sonuc
def permutasyon(n,r):
    sonuc=faktoriyel(n)/faktoriyel(n-r)
    return sonuc
def ucgenalan(yükseklik,taban):
    sonuc=yükseklik*taban/2
    return sonuc
def cembercevre(yarıcap):
    sonuc=2*3.14*yarıcap
    return sonuc
def kombinasyon(n,r):
    sonuc=faktoriyel(n)/faktoriyel(r)*(faktoriyel(n-r))
    return sonuc
