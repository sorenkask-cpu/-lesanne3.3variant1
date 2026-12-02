print("*** Arvu uurimine ***")
print()
while True: #Lisasin :
    try:
        arv = abs(int(input("Sisesta täisarv => "))) #Lisasin kolmanda aulu una üks oli puu du
        break
    except ValueError:
        print("See ei ole täisarv")
if arv == 0: #jutumärgid olid ebavajalikud ma eemaldasin need
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0 #üks võrdusmärk oli liiga palju 
    while b > 0:
        number = b % 10 #parandasin / pidi kasutama %
        summa += number # =+ pidi olema+=
        if number > suurim: #PARANDASI > PEAB OLEMA < asemel
            suurim = number
        b = b // 10
    print("Numbrite summa:", summa) #lisasin puuduva koma
    print("Suurim number:", suurim)
    print()

    b = arv #lisasin selle kuna see on vajalik et öötaks tagurpidi arvu kasutamine.

    tagurpidi = 0
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv: #= asemel ==
        print("Arv on palindroom")    #jutmärgi asemel oli ülakoma
    else:  #lisasin kooloni
        print("Arv ei ole palindroom")

    #Lisaülesanne kontrollime kas arv jagub kolmega

    if summa % 3 == 0:
        print("Arv jagub kolmega")
    else:
        print("Arv ei jagu kolmega")



